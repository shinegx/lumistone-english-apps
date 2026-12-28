// LumiStone 付费门一期核心逻辑（与数据库适配层分离，便于本地测试）
// 集合：users / entitlements / activation_codes / progress
// 密码 scrypt 加盐哈希；登录 token 为 HMAC 签名，密钥来自环境变量 LUMI_SECRET。
const crypto = require("crypto");

const BOOK_NAMES = {
  sm2: "Super Minds 2 互动系列",
  sm3: "Super Minds 3 互动系列",
  re2: "Reading Explorer 2 精读系列",
  ref: "Reading Explorer Foundations 精读系列",
  gwf: "Great Writing Foundations 大写作",
  french: "Core French 法语核心课",
  placement: "LumiStone 入学测试"
};
const TOKEN_DAYS = 180;

function hashPassword(pw, salt) {
  return crypto.scryptSync(pw, salt, 64).toString("hex");
}
function signToken(secret, phone) {
  const exp = Date.now() + TOKEN_DAYS * 24 * 3600 * 1000;
  const payload = Buffer.from(JSON.stringify({ phone, exp })).toString("base64url");
  const sig = crypto.createHmac("sha256", secret).update(payload).digest("base64url");
  return payload + "." + sig;
}
function verifyToken(secret, token) {
  if (!token || token.indexOf(".") < 0) return null;
  const [payload, sig] = token.split(".");
  const expect = crypto.createHmac("sha256", secret).update(payload).digest("base64url");
  if (!crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(expect))) return null;
  try {
    const data = JSON.parse(Buffer.from(payload, "base64url").toString());
    if (!data.phone || data.exp < Date.now()) return null;
    return data.phone;
  } catch (e) { return null; }
}
function normPhone(p) { return String(p || "").replace(/[\s-]/g, ""); }
// 区号上线前注册的账号存的是裸号码（无 +86/+1），登录/查重时一并匹配，避免老家长被锁在门外。
function phoneVariants(phone) {
  const out = [phone];
  for (const cc of ["86", "60", "65", "1"]) {
    if (phone.indexOf("+" + cc) === 0) { out.push(phone.slice(cc.length + 1)); break; }
  }
  return out;
}

// db 适配层接口：
//   getUser(phone) / addUser(doc) / getBooks(phone) / addEntitlement(phone, book)
//   getCode(code) / markCodeUsed(code, phone) / upsertProgress(phone, unitId, stars)
//   getProgress(phone) -> {unitId: {stars, updatedAt}}
function createApi(db, secret) {
  async function ownedBooks(phone) { return db.getBooks(phone); }

  return {
    async handle(req) {
      const action = req.action;
      try {
        if (action === "register") {
          const phone = normPhone(req.phone);
          if (!/^\+?\d{7,15}$/.test(phone)) return err("请输入正确的手机号");
          if (!req.password || req.password.length < 6) return err("密码至少 6 位");
          const studentCn = String(req.studentCn || "").trim().slice(0, 30);
          const studentEn = String(req.studentEn || "").trim().slice(0, 50);
          const className = String(req.className || "").trim().slice(0, 50);
          if (!studentCn) return err("请填写学生中文姓名");
          if (!studentEn) return err("请填写学生英文姓名");
          if (!className) return err("请填写班级 / 课程");
          for (const v of phoneVariants(phone)) {
            if (await db.getUser(v)) return err("该手机号已注册，请直接登录");
          }
          const salt = crypto.randomBytes(16).toString("hex");
          await db.addUser({ phone, salt, hash: hashPassword(req.password, salt), studentCn, studentEn, className, createdAt: Date.now() });
          return { ok: true, token: signToken(secret, phone), phone };
        }
        if (action === "login") {
          const phone = normPhone(req.phone);
          let user = null;
          for (const v of phoneVariants(phone)) { user = await db.getUser(v); if (user) break; }
          if (!user) return err("该手机号尚未注册，请先注册");
          if (hashPassword(req.password || "", user.salt) !== user.hash) return err("密码不正确");
          return { ok: true, token: signToken(secret, user.phone), phone: user.phone };
        }

        const phone = verifyToken(secret, req.token);
        if (!phone) return err("登录已过期，请重新登录");

        if (action === "me") {
          const placementGrades = db.getPlacementGrades ? await db.getPlacementGrades(phone) : [];
          const user = await db.getUser(phone);
          // 超级管理员：users 文档 admin:true（只能在 CloudBase 控制台手动置位，
          // 无任何前端/接口提权入口）。返回全部书目 + admin 标记，账号页据此
          // 显示整个课程目录，未来新册自动可见，无需再激活。
          const isAdmin = !!(user && user.admin === true);
          let books = await ownedBooks(phone);
          if (isAdmin) books = Array.from(new Set(books.concat(Object.keys(BOOK_NAMES))));
          return { ok: true, phone, books, admin: isAdmin, placementGrades: isAdmin ? [1,2,3,4,5,6] : placementGrades,
            studentCn: (user && user.studentCn) || "", studentEn: (user && user.studentEn) || "",
            className: (user && user.className) || "" };
        }
        if (action === "redeem") {
          const code = String(req.code || "").trim().toUpperCase();
          const rec = await db.getCode(code);
          if (!rec) return err("激活码不正确，请核对后重试");
          if (rec.usedBy && rec.usedBy !== phone) return err("该激活码已被使用");
          const meUser = await db.getUser(phone);
          if (meUser && meUser.admin === true) return err("管理员账号已开通全部课程，无需激活");
          const books = await ownedBooks(phone);
          if (books.indexOf(rec.book) >= 0) return err("你已开通这门课程，无需重复激活");
          await db.markCodeUsed(code, phone);
          await db.addEntitlement(phone, rec.book);
          return { ok: true, book: rec.book, bookName: BOOK_NAMES[rec.book] || rec.book };
        }
        if (action === "report") {
          const stars = Math.max(0, Math.floor(Number(req.stars) || 0));
          if (!req.unitId) return err("缺少单元");
          await db.upsertProgress(phone, String(req.unitId), stars);
          return { ok: true };
        }
        if (action === "progress") {
          return { ok: true, progress: await db.getProgress(phone) };
        }
        if (action === "submitRecording") {
          const grade = Math.floor(Number(req.grade) || 0);
          if (grade < 1 || grade > 6) return err("年级不正确");
          const mime = String(req.mime || "audio/webm").split(";")[0].trim().toLowerCase();
          const exts = { "audio/webm": "webm", "audio/mp4": "m4a", "audio/ogg": "ogg", "audio/mpeg": "mp3", "audio/wav": "wav", "audio/x-m4a": "m4a" };
          if (!exts[mime]) return err("录音格式不支持，请换浏览器重试");
          const b64 = String(req.audioBase64 || "");
          if (!b64 || b64.length > 3600000) return err("录音太长，请控制在90秒内重录");
          const buf = Buffer.from(b64, "base64");
          if (!buf.length || buf.length > 2700000) return err("录音太长，请控制在90秒内重录");
          const user = await db.getUser(phone);
          const isAdm = !!(user && user.admin === true);
          if (!isAdm && db.getPlacementGrades) {
            const pg = await db.getPlacementGrades(phone);
            if (pg.indexOf(grade) < 0) return err("该年级入学测试未开通，请联系老师获取激活码");
          }
          const cloudPath = "recordings/" + phone.replace(/[^0-9]/g, "") + "/" + Date.now() + "-" +
            crypto.randomBytes(4).toString("hex") + "-grade" + grade + "." + exts[mime];
          const fileID = await db.uploadAudio(cloudPath, buf);
          const id = await db.addRecording({
            phone, grade, question: String(req.question || "").slice(0, 300),
            mime, size: buf.length, fileID, cloudPath,
            studentCn: (user && user.studentCn) || "", studentEn: (user && user.studentEn) || "",
            className: (user && user.className) || "", createdAt: Date.now()
          });
          return { ok: true, id };
        }
        if (action === "listRecordings") {
          const user = await db.getUser(phone);
          const isAdmin = !!(user && user.admin === true);
          const rows = await db.listRecordings(isAdmin ? null : phone);
          return { ok: true, admin: isAdmin, recordings: rows.map((r) => ({
            id: r._id, grade: r.grade, question: r.question, createdAt: r.createdAt,
            studentCn: r.studentCn || "", studentEn: r.studentEn || "",
            className: r.className || "", phone: isAdmin ? r.phone : undefined
          })) };
        }
        if (action === "getRecording") {
          const rec = await db.getRecording(String(req.id || ""));
          if (!rec) return err("录音不存在");
          const user = await db.getUser(phone);
          const isAdmin = !!(user && user.admin === true);
          if (!isAdmin && rec.phone !== phone) return err("无权查看这条录音");
          const url = await db.getAudioUrl(rec.fileID);
          if (!url) return err("录音暂时无法播放，请稍后再试");
          return { ok: true, url, mime: rec.mime };
        }

        // ---- 入学测试激活码：一次性、绑账号、只解锁对应年级 ----
        if (action === "redeemPlacementCode") {
          const code = String(req.code || "").trim().toUpperCase();
          if (!code) return err("请输入激活码");
          const rec = await db.getPlacementCode(code);
          if (!rec) return err("激活码不正确，请核对后重试");
          if (rec.voided) return err("该激活码已作废，请联系老师");
          if (rec.usedBy) return err("该激活码已被使用");
          const grades = await db.getPlacementGrades(phone);
          if (grades.indexOf(rec.grade) >= 0) return err("你已开通" + rec.grade + "年级入学测试，无需重复激活");
          const claimed = await db.claimPlacementCode(code, phone);
          if (!claimed) return err("该激活码已被使用");
          await db.addPlacementUnlock(phone, rec.grade, code);
          return { ok: true, grade: rec.grade, placementGrades: grades.concat([rec.grade]) };
        }
        if (action === "adminGenPlacementCode" || action === "adminListPlacementCodes" ||
            action === "adminVoidPlacementCode" || action === "adminSeedPlacementCodes") {
          const user = await db.getUser(phone);
          if (!user || user.admin !== true) return err("无权操作");
          if (action === "adminListPlacementCodes") {
            const rows = await db.listPlacementCodes();
            return { ok: true, codes: rows.map((r) => ({ code: r.code, grade: r.grade,
              usedBy: r.usedBy || "", usedAt: r.usedAt || 0, voided: !!r.voided, createdAt: r.createdAt || 0 })) };
          }
          if (action === "adminVoidPlacementCode") {
            const code = String(req.code || "").trim().toUpperCase();
            const rec = await db.getPlacementCode(code);
            if (!rec) return err("激活码不存在");
            if (rec.usedBy) return err("已使用的激活码不能作废");
            await db.voidPlacementCode(code);
            return { ok: true };
          }
          const alphabet = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";
          const genCode = (grade) => {
            const part = () => Array.from(crypto.randomBytes(4)).map((b) => alphabet[b % alphabet.length]).join("");
            return "TEST-G" + grade + "-" + part() + "-" + part();
          };
          if (action === "adminGenPlacementCode") {
            const grade = Math.floor(Number(req.grade) || 0);
            if (grade < 1 || grade > 6) return err("年级不正确");
            let code = genCode(grade);
            while (await db.getPlacementCode(code)) code = genCode(grade);
            await db.addPlacementCode({ code, grade, usedBy: "", usedAt: 0, voided: false, createdAt: Date.now() });
            return { ok: true, code, grade };
          }
          // adminSeedPlacementCodes：预生成码批量入库（幂等，已存在跳过）
          const list = Array.isArray(req.codes) ? req.codes.slice(0, 60) : [];
          let added = 0;
          for (const item of list) {
            const grade = Math.floor(Number(item && item.grade) || 0);
            const code = String((item && item.code) || "").trim().toUpperCase();
            if (grade < 1 || grade > 6 || !/^TEST-G[1-6]-[A-Z0-9]{4}-[A-Z0-9]{4}$/.test(code)) continue;
            if (await db.getPlacementCode(code)) continue;
            await db.addPlacementCode({ code, grade, usedBy: "", usedAt: 0, voided: false, createdAt: Date.now() });
            added++;
          }
          return { ok: true, added };
        }
        return err("未知操作");
      } catch (e) {
        return err("服务器出错，请稍后再试");
      }
    }
  };
  function err(message) { return { ok: false, error: message }; }
}

module.exports = { createApi, BOOK_NAMES, _test: { hashPassword, signToken, verifyToken } };
