// 腾讯云 CloudBase 云函数 lumi-api（HTTP 访问服务触发）
// 部署前在控制台：建集合 users/entitlements/activation_codes/progress/recordings/placement_codes/placement_unlocks；
// 云函数环境变量设置 LUMI_SECRET 为随机长字符串；开通 HTTP 访问服务路径 /lumi-api。
const cloudbase = require("@cloudbase/node-sdk");
const { createApi } = require("./core");

const app = cloudbase.init({ env: "lumistone-d9gz80tdj8935b3a5" });
const db = app.database();

const adapter = {
  async getUser(phone) {
    const r = await db.collection("users").where({ phone }).limit(1).get();
    return r.data[0] || null;
  },
  async addUser(doc) { await db.collection("users").add(doc); },
  async getBooks(phone) {
    const r = await db.collection("entitlements").where({ phone }).get();
    return r.data.map((d) => d.book);
  },
  async addEntitlement(phone, book) {
    await db.collection("entitlements").add({ phone, book, createdAt: Date.now() });
  },
  async getCode(code) {
    const r = await db.collection("activation_codes").where({ code }).limit(1).get();
    return r.data[0] || null;
  },
  async markCodeUsed(code, phone) {
    await db.collection("activation_codes").where({ code }).update({ usedBy: phone, usedAt: Date.now() });
  },
  async upsertProgress(phone, unitId, stars) {
    const col = db.collection("progress");
    const r = await col.where({ phone, unitId }).limit(1).get();
    if (r.data[0]) {
      if (stars > (r.data[0].stars || 0)) {
        await col.doc(r.data[0]._id).update({ stars, updatedAt: Date.now() });
      } else {
        await col.doc(r.data[0]._id).update({ updatedAt: Date.now() });
      }
    } else {
      await col.add({ phone, unitId, stars, updatedAt: Date.now() });
    }
  },
  async uploadAudio(cloudPath, buf) {
    const r = await app.uploadFile({ cloudPath, fileContent: buf });
    return r.fileID;
  },
  async addRecording(doc) {
    try { await db.createCollection("recordings"); } catch (e) {}
    const r = await db.collection("recordings").add(doc);
    return r.id || r._id || "";
  },
  async listRecordings(phone) {
    const col = db.collection("recordings");
    const q = phone ? col.where({ phone }) : col;
    const r = await q.orderBy("createdAt", "desc").limit(100).get();
    return r.data;
  },
  async getRecording(id) {
    if (!id) return null;
    const r = await db.collection("recordings").doc(id).get();
    return (r.data && r.data[0]) || null;
  },
  async getAudioUrl(fileID) {
    const r = await app.getTempFileURL({ fileList: [{ fileID, maxAge: 3600 }] });
    const f = r.fileList && r.fileList[0];
    return (f && (f.tempFileURL || f.download_url)) || "";
  },

  async addPlacementCode(doc) {
    try { await db.createCollection("placement_codes"); } catch (e) {}
    await db.collection("placement_codes").add(doc);
  },
  async getPlacementCode(code) {
    try {
      const r = await db.collection("placement_codes").where({ code }).limit(1).get();
      return r.data[0] || null;
    } catch (e) { return null; }
  },
  async listPlacementCodes() {
    try {
      const r = await db.collection("placement_codes").orderBy("createdAt", "desc").limit(200).get();
      return r.data;
    } catch (e) { return []; }
  },
  async claimPlacementCode(code, phone) {
    // 原子抢占：仅当未使用且未作废时更新成功，防重复兑换
    const _ = db.command;
    const r = await db.collection("placement_codes")
      .where({ code, usedBy: _.eq(""), voided: _.neq(true) })
      .update({ usedBy: phone, usedAt: Date.now() });
    return !!(r && r.stats && r.stats.updated > 0);
  },
  async voidPlacementCode(code) {
    await db.collection("placement_codes").where({ code }).update({ voided: true });
  },
  async addPlacementUnlock(phone, grade, code) {
    try { await db.createCollection("placement_unlocks"); } catch (e) {}
    await db.collection("placement_unlocks").add({ phone, grade, code, createdAt: Date.now() });
  },
  async getPlacementGrades(phone) {
    try {
      const r = await db.collection("placement_unlocks").where({ phone }).get();
      return Array.from(new Set(r.data.map((d) => d.grade)));
    } catch (e) { return []; }
  },
  async getProgress(phone) {
    const r = await col_get(phone);
    const out = {};
    r.forEach((d) => { out[d.unitId] = { stars: d.stars, updatedAt: d.updatedAt }; });
    return out;
    async function col_get(p) {
      const res = await db.collection("progress").where({ phone: p }).get();
      return res.data;
    }
  }
};

const api = createApi(adapter, process.env.LUMI_SECRET || "");

exports.main = async (event) => {
  let body = {};
  try {
    if (event && event.action) body = event;
    else if (event && typeof event.body === "object" && event.body) body = event.body;
    else {
      let raw = (event && event.body) || "{}";
      if (event && event.isBase64Encoded) raw = Buffer.from(raw, "base64").toString("utf8");
      body = JSON.parse(raw || "{}");
    }
  } catch (e) {}
  const headers = event.headers || {};
  const auth = headers.authorization || headers.Authorization || "";
  if (auth) body.token = auth.replace(/^Bearer\s+/i, "");
  const result = await api.handle(body);
  return {
    statusCode: 200,
    headers: {
      "Content-Type": "application/json",
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Headers": "Content-Type, Authorization",
      "Access-Control-Allow-Methods": "POST, OPTIONS"
    },
    body: JSON.stringify(result)
  };
};
