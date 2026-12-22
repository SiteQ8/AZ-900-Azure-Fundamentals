(function () {
  var d = document, root = d.documentElement;
  var $ = function (id) { return d.getElementById(id); };
  var keep = function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };

  /* dark and light */
  var theme = $("theme");
  function nameTheme() {
    var to = root.dataset.theme === "dark" ? "light" : "dark";
    theme.textContent = (root.lang === "ar" && theme.getAttribute("data-" + to + "-ar")) || theme.getAttribute("data-" + to);
  }
  if (theme) {
    nameTheme();
    theme.addEventListener("click", function () {
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
      keep("az900-theme", root.dataset.theme);
      nameTheme();
    });
  }

  /* the front page holds both languages, and its links follow the one on show */
  var lang = $("lang");
  function setLang(to) {
    root.lang = to;
    root.dir = to === "ar" ? "rtl" : "ltr";
    d.title = root.getAttribute("data-title-" + to);
    lang.textContent = to === "ar" ? "English" : "العربية";
    lang.lang = to === "ar" ? "en" : "ar";
    d.querySelectorAll("a[data-ar]").forEach(function (a) {
      if (!a.dataset.en) a.dataset.en = a.getAttribute("href");
      a.setAttribute("href", a.dataset[to]);
    });
    nameTheme();
  }
  if (lang) {
    if (root.lang === "ar") setLang("ar");
    lang.addEventListener("click", function () {
      setLang(root.lang === "ar" ? "en" : "ar");
      keep("az900-lang", root.lang);
    });
  }

  /* the list of sections stays open beside the text and shows where you are */
  var toc = d.querySelector(".toc");
  if (toc) {
    var wide = matchMedia("(min-width:1001px)");
    var fit = function () { toc.open = wide.matches; };
    fit(); wide.addEventListener("change", fit);
    toc.querySelector("summary").addEventListener("click", function (e) { if (wide.matches) e.preventDefault(); });
    toc.addEventListener("click", function (e) { if (e.target.closest("a") && !wide.matches) toc.open = false; });
    var heads = d.querySelectorAll(".text h2[id]"), links = toc.querySelectorAll("a");
    var mark = function () {
      var at = 0;
      heads.forEach(function (h, i) { if (h.getBoundingClientRect().top < innerHeight * .3) at = i; });
      if (innerHeight + scrollY > d.body.scrollHeight - 4) at = heads.length - 1;
      links.forEach(function (a, i) { if (i === at) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current"); });
    };
    addEventListener("scroll", mark, { passive: true }); mark();
  }

  /* the practice quiz: the questions keep their order and the options are shuffled */
  var box = $("quiz");
  if (!box) return;
  var data = JSON.parse($("quiz-data").textContent), W = data.words, Q = data.questions, i, score, missed;
  var TICK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.500l4.500 4.500L19 7"/></svg>';
  var CROSS = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.500" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  function shuffled(list) {
    var a = list.slice();
    for (var k = a.length - 1; k > 0; k--) { var j = Math.floor(Math.random() * (k + 1)), t = a[k]; a[k] = a[j]; a[j] = t; }
    return a;
  }
  function ask() {
    var q = Q[i], opts = shuffled(q.opts);
    box.innerHTML = '<div class="q-at"><span>' + W.at.replace("{i}", i + 1).replace("{n}", Q.length) + '</span><i><i style="width:' + (i / Q.length * 100) + '%"></i></i></div>' +
      '<h2 tabindex="-1">' + esc(q.q) + '</h2><div class="opts">' +
      opts.map(function (o, n) { return '<button type="button" data-n="' + n + '"><span>' + W.letters[n] + "</span>" + "<div>" + esc(o.t) + "</div></button>"; }).join("") +
      '</div><p class="why" aria-live="polite"></p>';
    box.querySelector(".opts").addEventListener("click", function (e) {
      var b = e.target.closest("button");
      if (!b || b.disabled) return;
      var ok = opts[b.dataset.n].c;
      if (ok) score++; else missed.push(q);
      box.querySelectorAll(".opts button").forEach(function (x, n) {
        x.disabled = true;
        if (opts[n].c) { x.className = "right"; x.insertAdjacentHTML("beforeend", TICK); }
      });
      if (!ok) { b.className = "wrong"; b.insertAdjacentHTML("beforeend", CROSS); }
      box.querySelector(".why").innerHTML = "<b>" + (ok ? W.ok : W.no) + "</b> " + esc(q.why);
      box.insertAdjacentHTML("beforeend", '<button type="button" class="btn move">' + (i < Q.length - 1 ? W.next : W.end) + "</button>");
      var move = box.querySelector(".move");
      move.addEventListener("click", function () { i++; if (i < Q.length) ask(); else end(); box.querySelector("h2").focus({ preventScroll: true }); });
      move.focus({ preventScroll: true });
    });
  }
  function end() {
    var p = Math.round(score / Q.length * 100);
    box.innerHTML = '<h2 class="score" tabindex="-1">' + W.score.replace("{s}", score).replace("{n}", Q.length).replace("{p}", p) + "</h2><p>" + (p >= 70 ? W.pass : W.fail) + "</p>" +
      '<button type="button" class="btn move">' + W.again + "</button>" +
      (missed.length ? "<h3>" + W.missed + '</h3><ul class="missed">' + missed.map(function (q) {
        return "<li><strong>" + esc(q.q) + "</strong><p>" + esc(q.opts.filter(function (o) { return o.c; })[0].t) + "</p><p>" + esc(q.why) + "</p></li>";
      }).join("") + "</ul>" : "");
    box.querySelector(".move").addEventListener("click", start);
    scrollTo(0, 0);
  }
  function start() { i = 0; score = 0; missed = []; ask(); }
  start();
})();
