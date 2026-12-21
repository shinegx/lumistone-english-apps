// LumiStone 账号客户端（付费门一期）
// 登录状态存 localStorage，家长只注册登录一次。
// API 地址：腾讯云 CloudBase HTTP 访问服务触发的云函数 lumi-api。
// 部署后如域名不同，只改下面一行。
(function () {
  var API = "https://lumistone-d9gz80tdj8935b3a5-1557146750.ap-shanghai.app.tcloudbase.com/lumi-api";
  var TOKEN_KEY = "lumi_token_v1";
  var PHONE_KEY = "lumi_phone_v1";

  function token() { try { return localStorage.getItem(TOKEN_KEY) || ""; } catch (e) { return ""; } }
  function phone() { try { return localStorage.getItem(PHONE_KEY) || ""; } catch (e) { return ""; } }
  function save(t, p) { try { localStorage.setItem(TOKEN_KEY, t); localStorage.setItem(PHONE_KEY, p); } catch (e) {} }
  function clear() { try { localStorage.removeItem(TOKEN_KEY); localStorage.removeItem(PHONE_KEY); } catch (e) {} }

  function call(action, data, keepalive) {
    var body = Object.assign({ action: action }, data || {});
    var headers = { "Content-Type": "application/json" };
    // 腾讯云 HTTP 网关会改写/吞掉 Authorization 头，token 必须同时放 body。
    // register/login 不带旧 token，避免旧登录态污染新注册/登录。
    if (action !== "register" && action !== "login" && token()) {
      body.token = token();
      headers["Authorization"] = "Bearer " + token();
    }
    return fetch(API, { method: "POST", headers: headers, body: JSON.stringify(body), keepalive: !!keepalive })
      .then(function (r) { return r.json().catch(function () { return { ok: false, error: "服务器无响应" }; }); })
      .then(function (j) {
        if (!j.ok) throw new Error(j.error || "操作失败，请稍后再试");
        return j;
      });
  }

  var cache = {};
  function cached(action) {
    var now = Date.now();
    if (cache[action] && now - cache[action].at < 30000) return cache[action].p;
    var p = call(action, {});
    cache[action] = { at: now, p: p };
    p.catch(function () { if (cache[action] && cache[action].p === p) delete cache[action]; });
    return p;
  }

  window.LumiAccount = {
    api: API,
    isLoggedIn: function () { return !!token(); },
    phone: phone,
    register: function (p, pw, extra) {
      var data = { phone: p, password: pw };
      if (extra) { data.studentCn = extra.studentCn || ""; data.studentEn = extra.studentEn || ""; data.className = extra.className || ""; }
      return call("register", data).then(function (j) { save(j.token, p); return j; });
    },
    login: function (p, pw) {
      return call("login", { phone: p, password: pw }).then(function (j) { save(j.token, p); return j; });
    },
    logout: function () { clear(); },
    me: function () { return cached("me"); },
    redeem: function (code) { return call("redeem", { code: code }); },
    progress: function () { return cached("progress"); },
    report: function (unitId, stars, keepalive) {
      if (!token()) return Promise.resolve(null); // 未登录玩试玩不报错
      return call("report", { unitId: unitId, stars: stars }, keepalive).catch(function () { return null; });
    }
  };

  // 单元页星数上报：扫描本页 localStorage 里该单元的进度，取星数总和上报。
  // 用法：单元页引入本文件后调用 LumiAccount.watchUnit("sm2-unit6")。
  window.LumiAccount.watchUnit = function (unitId) {
    // 只算本单元的进度键：全站同源，localStorage 里有所有单元的进度，
    // 不过滤会把其他单元的星星也上报到本单元（星数超过满星）。
    // 键名前缀：sm2-unit6→sm2u6_、re2-unit1a→re2u1a_、ref-unit9b→ref9b
    var m = /^(sm2|sm3|re2|ref)-unit(.+)$/.exec(unitId || "");
    var prefix = m ? (m[1] === "ref" ? "ref" + m[2] : m[1] + "u" + m[2] + "_") : null;
    // 节流上报（省腾讯云资源点：数据库按5分钟窗口计费，空闲窗口免费）：
    // - 已上报值存本地，打开页面星数没变 = 零请求；
    // - 变化先暂存，距上次上报满60秒才合并报最新值；
    // - 页面隐藏/离开时立即用 keepalive 补报；失败退避重试。
    var SENT_KEY = "lumi_reported_" + unitId;
    var sent = -1;
    try { sent = parseInt(localStorage.getItem(SENT_KEY), 10); if (isNaN(sent)) sent = -1; } catch (e) {}
    var pending = -1, lastSentAt = 0, timer = null, backoff = 60000, sending = false;
    function flush(keepalive) {
      if (pending <= 0 || pending === sent || sending) return;
      var wait = Math.max(0, 60000 - (Date.now() - lastSentAt));
      if (!keepalive && wait > 0) { schedule(wait); return; }
      var value = pending;
      sending = true;
      window.LumiAccount.report(unitId, value, keepalive).then(function (j) {
        sending = false;
        if (j) {
          sent = value; lastSentAt = Date.now(); backoff = 60000;
          try { localStorage.setItem(SENT_KEY, String(value)); } catch (e) {}
          if (pending === value) pending = -1;
          if (pending > 0 && pending !== sent) schedule(60000);
        } else if (window.LumiAccount.isLoggedIn()) {
          schedule(backoff);
          backoff = Math.min(backoff * 2, 300000);
        }
      });
    }
    function schedule(ms) {
      if (timer) return;
      timer = setTimeout(function () { timer = null; flush(false); }, ms);
    }
    function scan() {
      var total = 0;
      try {
        for (var i = 0; i < localStorage.length; i++) {
          var k = localStorage.key(i);
          if (!k || k.indexOf("lumi_") === 0) continue;
          if (!/(progress|stars)/.test(k)) continue;
          if (prefix && k.indexOf(prefix) !== 0) continue;
          var v;
          try { v = JSON.parse(localStorage.getItem(k)); } catch (e) { continue; }
          total += sumStars(v);
        }
      } catch (e) {}
      if (total > 0 && total !== sent) {
        pending = total;
        // 首次同步（本地无已上报记录）立即报；之后变化满60秒合并报。
        if (sent < 0) flush(true); else flush(false);
      }
    }
    function sumStars(v) {
      // 三种进度结构都要全算：SM {best:{},games:{}}、RE {题id:1}、REF [题id,...]
      if (typeof v === "number") return v;
      if (Array.isArray(v)) {
        return v.reduce(function (a, x) { return a + (typeof x === "number" ? x : 1); }, 0);
      }
      if (v && typeof v === "object") {
        return Object.keys(v).reduce(function (a, k) { return a + sumStars(v[k]); }, 0);
      }
      return 0;
    }
    scan();
    setInterval(scan, 15000); // 本地扫描不发请求；上报由 flush 节流
    document.addEventListener("visibilitychange", function () { if (document.hidden) { scan(); flush(true); } });
    window.addEventListener("pagehide", function () { scan(); flush(true); });
  };
})();
