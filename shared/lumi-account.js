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

  function call(action, data) {
    var body = Object.assign({ action: action }, data || {});
    var headers = { "Content-Type": "application/json" };
    // 腾讯云 HTTP 网关会改写/吞掉 Authorization 头，token 必须同时放 body。
    // register/login 不带旧 token，避免旧登录态污染新注册/登录。
    if (action !== "register" && action !== "login" && token()) {
      body.token = token();
      headers["Authorization"] = "Bearer " + token();
    }
    return fetch(API, { method: "POST", headers: headers, body: JSON.stringify(body) })
      .then(function (r) { return r.json().catch(function () { return { ok: false, error: "服务器无响应" }; }); })
      .then(function (j) {
        if (!j.ok) throw new Error(j.error || "操作失败，请稍后再试");
        return j;
      });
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
    me: function () { return call("me", {}); },
    redeem: function (code) { return call("redeem", { code: code }); },
    progress: function () { return call("progress", {}); },
    report: function (unitId, stars) {
      if (!token()) return Promise.resolve(null); // 未登录玩试玩不报错
      return call("report", { unitId: unitId, stars: stars }).catch(function () { return null; });
    }
  };

  // 单元页星数上报：扫描本页 localStorage 里该单元的进度，取星数总和上报。
  // 用法：单元页引入本文件后调用 LumiAccount.watchUnit("sm2-unit6")。
  window.LumiAccount.watchUnit = function (unitId) {
    var last = -1;
    function scan() {
      var total = 0;
      try {
        for (var i = 0; i < localStorage.length; i++) {
          var k = localStorage.key(i);
          if (!k || k.indexOf("lumi_") === 0) continue;
          if (!/(progress|stars)/.test(k)) continue;
          var v;
          try { v = JSON.parse(localStorage.getItem(k)); } catch (e) { continue; }
          total += sumStars(v);
        }
      } catch (e) {}
      if (total !== last && total > 0) {
        last = total;
        window.LumiAccount.report(unitId, total);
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
    setInterval(scan, 15000);
    document.addEventListener("visibilitychange", function () { if (document.hidden) scan(); });
    window.addEventListener("pagehide", scan);
  };
})();
