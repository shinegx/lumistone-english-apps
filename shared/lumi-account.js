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

  // 错误分类（2026-12-22 修误报）：家长看到什么取决于 kind，不许混报。
  // kind=auth    服务端明确说登录失效（token 无效/真过期）
  // kind=network 断网/超时/网关或服务器 5xx/响应不是 JSON —— 绝不能说成登录过期
  // kind=business 密码错、未注册、激活码错等业务错误，message 是服务端原话
  function makeErr(kind, message) {
    var e = new Error(message);
    e.kind = kind;
    return e;
  }
  var TIMEOUT_MS = 15000;
  function callOnce(action, data, keepalive, timeoutMs) {
    var body = Object.assign({ action: action }, data || {});
    var headers = { "Content-Type": "application/json" };
    // 腾讯云 HTTP 网关会改写/吞掉 Authorization 头，token 必须同时放 body。
    // register/login 不带旧 token，避免旧登录态污染新注册/登录。
    if (action !== "register" && action !== "login" && token()) {
      body.token = token();
      headers["Authorization"] = "Bearer " + token();
    }
    var ctrl = (typeof AbortController !== "undefined" && !keepalive) ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, timeoutMs || TIMEOUT_MS) : null;
    var opts = { method: "POST", headers: headers, body: JSON.stringify(body), keepalive: !!keepalive };
    if (ctrl) opts.signal = ctrl.signal;
    return fetch(API, opts)
      .then(function (r) {
        return r.json().catch(function () { return null; }).then(function (j) {
          if (!j || typeof j.ok === "undefined") throw makeErr("network", "网络不稳定，请检查网络后重试");
          if (!j.ok) {
            if (r.status >= 500) throw makeErr("network", "网络不稳定，请检查网络后重试");
            if (j.error === "登录已过期，请重新登录") throw makeErr("auth", j.error);
            throw makeErr("business", j.error || "操作失败，请稍后再试");
          }
          return j;
        });
      })
      .catch(function (e) {
        if (e && e.kind) throw e;
        // fetch 本身 reject：断网、DNS、超时 abort、CORS —— 都是网络类
        throw makeErr("network", "网络不稳定，请检查网络后重试");
      })
      .then(function (j) { if (timer) clearTimeout(timer); return j; },
            function (e) { if (timer) clearTimeout(timer); throw e; });
  }
  function call(action, data, keepalive) {
    // 登录/注册遇网络错误自动重试一次（省点：只重试一次，业务错误不重试）。
    var retryable = (action === "login" || action === "register");
    return callOnce(action, data, keepalive).catch(function (e) {
      if (!retryable || !e || e.kind !== "network") throw e;
      return new Promise(function (res) { setTimeout(res, 800); })
        .then(function () { return callOnce(action, data, keepalive); });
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
      return call("register", data).then(function (j) { cache = {}; save(j.token, p); return j; });
    },
    login: function (p, pw) {
      return call("login", { phone: p, password: pw }).then(function (j) { cache = {}; save(j.token, p); return j; });
    },
    logout: function () { cache = {}; clear(); },
    // 只清失效 token、保留手机号方便预填（自动登录失败时用，不弹任何提示）
    clearToken: function () { cache = {}; try { localStorage.removeItem(TOKEN_KEY); } catch (e) {} },
    me: function () {
      var self = this;
      return cached("me").then(function (j) {
        if (j && j.placementGrades) self.cachePlacementGrades(j.placementGrades);
        return j;
      });
    },
    redeem: function (code) { return call("redeem", { code: code }).then(function (j) { cache = {}; return j; }); },
    // 入学测试激活码：解锁年级本地缓存（省点，年级页守卫先查缓存零请求）
    placementGradesCached: function () {
      try { return JSON.parse(localStorage.getItem("lumi_placement_grades_" + phone()) || "[]"); } catch (e) { return []; }
    },
    cachePlacementGrades: function (grades) {
      try { localStorage.setItem("lumi_placement_grades_" + phone(), JSON.stringify(grades || [])); } catch (e) {}
    },
    redeemPlacementCode: function (code) {
      var self = this;
      return call("redeemPlacementCode", { code: code }).then(function (j) {
        cache = {}; self.cachePlacementGrades(j.placementGrades || [j.grade]); return j;
      });
    },
    adminGenPlacementCode: function (grade) { return call("adminGenPlacementCode", { grade: grade }); },
    adminListPlacementCodes: function () { return call("adminListPlacementCodes", {}); },
    adminVoidPlacementCode: function (code) { return call("adminVoidPlacementCode", { code: code }); },
    progress: function () { return cached("progress"); },
    submitRecording: function (data) { return callOnce("submitRecording", data, false, 60000); },
    listRecordings: function () { return call("listRecordings", {}); },
    getRecording: function (id) { return call("getRecording", { id: id }); },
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
    var m = /^(sm2|sm3|re2|ref|gwf)-unit(.+)$/.exec(unitId || "") || /^(french)-lesson(.+)$/.exec(unitId || "");
    var prefix = m ? (m[1] === "ref" ? "ref" + m[2] : m[1] === "french" ? "frenchl" + m[2] + "_" : m[1] + "u" + m[2] + "_") : null;
    // 离开上报（省腾讯云资源点：数据库按5分钟窗口计费，空闲窗口免费）：
    // - 已上报值存本地，打开页面星数没变 = 零请求；
    // - 得星变化只本地暂存，玩的过程中不发任何上报请求；
    // - 只在页面隐藏/离开时用 keepalive 上报一次最新值；
    // - 上报失败不重试（已上报值不更新），下次打开单元页比对后自动补报。
    var SENT_KEY = "lumi_reported_" + unitId;
    var sent = -1;
    try { sent = parseInt(localStorage.getItem(SENT_KEY), 10); if (isNaN(sent)) sent = -1; } catch (e) {}
    var pending = -1, sending = false;
    function flush() {
      if (pending <= 0 || pending === sent || sending) return;
      var value = pending;
      sending = true;
      window.LumiAccount.report(unitId, value, true).then(function (j) {
        sending = false;
        if (j) {
          sent = value;
          try { localStorage.setItem(SENT_KEY, String(value)); } catch (e) {}
          if (pending === value) pending = -1;
        }
        // 失败：pending 保留、sent 不更新，下次打开页面自动补报，不在本页重试。
      });
    }
    function scan(initial) {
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
      if (total > 0 && total > sent) {
        pending = total;
        // 打开页面时发现未上报的变化（上次离开上报失败/未报/首次同步）立即补报；
        // 玩的过程中只暂存，等页面隐藏/离开时再报。
        if (initial) flush();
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
    scan(true);
    setInterval(function () { scan(false); }, 15000); // 本地扫描只暂存，不发请求
    document.addEventListener("visibilitychange", function () { if (document.hidden) { scan(false); flush(); } });
    window.addEventListener("pagehide", function () { scan(false); flush(); });
  };
})();
