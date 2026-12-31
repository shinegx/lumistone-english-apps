// Great Writing AI写作陪练云函数（腾讯云混元，扣资源点）
// 部署：控制台新建云函数 gwf-ai（Node.js，超时60秒），上传本目录；
// HTTP访问服务开通路径 /gwf-ai；AI模型在控制台「AI」开通混元。
// 密钥不进前端：混元调用走 CloudBase SDK 环境身份，无需前端密钥。
const cloudbase = require("@cloudbase/node-sdk");
const app = cloudbase.init({ env: "lumistone-d9gz80tdj8935b3a5", accessToken: process.env.CLOUDBASE_APIKEY });

exports.main = async (event) => {
  const headers = { "Content-Type": "application/json", "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
  const reply = (obj) => ({ statusCode: 200, headers, body: JSON.stringify(obj) });
  let body = {};
  try {
    if (event && event.sentence) body = event;
    else { let raw = (event && event.body) || "{}";
      if (event && event.isBase64Encoded) raw = Buffer.from(raw, "base64").toString("utf8");
      body = JSON.parse(raw || "{}"); }
  } catch (e) {}
  const sentence = String(body.sentence || "").trim().slice(0, 200);
  if (sentence.length < 3) return reply({ ok: false, error: "sentence too short" });
  try {
    const model = app.ai().createModel("deepseek");
    const result = await model.generateText({
      model: "deepseek-v4-flash",
      messages: [
        { role: "system", content: "You are a kind English writing teacher for a Canadian elementary student (Grade 3-6) learning Great Writing Foundations Unit 1 Sentences. Reply ONLY with JSON: {\"fixed\":\"corrected sentence\",\"levels\":[\"good\",\"better\",\"best\"],\"tip\":\"one short Chinese explanation\"}. Levels must keep the student's meaning, each longer/better: add adjective, then place/time, then because/and/but. Simple words only." },
        { role: "user", content: sentence }
      ]
    });
    const text = (result && result.text) || "";
    const m = text.match(/\{[\s\S]*\}/);
    const j = JSON.parse(m ? m[0] : text);
    if (!j.fixed || !Array.isArray(j.levels) || j.levels.length < 3) throw new Error("bad ai output");
    return reply({ ok: true, fixed: String(j.fixed), levels: j.levels.slice(0, 3).map(String), tip: String(j.tip || "") });
  } catch (e) {
    return reply({ ok: false, error: "AI unavailable: "+String(e&&e.message||e).slice(0,200) });
  }
};
