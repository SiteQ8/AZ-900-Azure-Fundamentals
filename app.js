(function () {
  var d = document, root = d.documentElement;
  root.classList.add("js");
  var slice = function (x) { return Array.prototype.slice.call(x); };
  var reduce = !!(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);

  /* theme toggle (initial theme is set by an inline script in <head>) */
  var tbtn = d.getElementById("theme-toggle");
  function setIcon() {
    if (tbtn) tbtn.textContent = root.getAttribute("data-theme") === "dark" ? "\u2600\uFE0F" : "\uD83C\uDF19";
  }
  setIcon();
  if (tbtn) tbtn.addEventListener("click", function () {
    var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem("az900-theme", next); } catch (e) {}
    setIcon();
  });

  /* reading progress + back to top */
  var prog = d.getElementById("progress"), totop = d.getElementById("totop");
  function onScroll() {
    if (prog) { var h = d.body.scrollHeight - innerHeight; prog.style.width = (h > 0 ? (scrollY / h) * 100 : 0) + "%"; }
    if (totop) totop.classList.toggle("show", scrollY > 500);
  }
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  if (totop) totop.addEventListener("click", function () { scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" }); });

  /* scroll reveal */
  var reveals = slice(d.querySelectorAll(".reveal"));
  if (!reduce && "IntersectionObserver" in window && reveals.length) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.06, rootMargin: "0px 0px -40px 0px" });
    reveals.forEach(function (el) { io.observe(el); });
  } else reveals.forEach(function (el) { el.classList.add("in"); });

  /* animated counters */
  var counters = slice(d.querySelectorAll("[data-count]"));
  function runCounter(el) {
    if (reduce) { el.textContent = el.getAttribute("data-count"); return; }
    var target = +el.getAttribute("data-count"), start = null, dur = 1000;
    requestAnimationFrame(function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      el.textContent = Math.floor((1 - Math.pow(1 - p, 3)) * target);
      if (p < 1) requestAnimationFrame(step); else el.textContent = target;
    });
  }
  if ("IntersectionObserver" in window && counters.length) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { runCounter(e.target); co.unobserve(e.target); } });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { co.observe(el); });
  } else counters.forEach(function (el) { el.textContent = el.getAttribute("data-count"); });

  /* confetti */
  function confetti() {
    if (reduce) return;
    var c = d.createElement("canvas"); c.className = "confetti-canvas"; d.body.appendChild(c);
    var ctx = c.getContext("2d"); c.width = innerWidth; c.height = innerHeight;
    var cols = ["#0078D4", "#6b4fc9", "#0b8a6b", "#d9791f", "#3b9eff", "#22c55e"];
    var parts = [];
    for (var k = 0; k < 150; k++) parts.push({ x: Math.random() * c.width, y: -20 - Math.random() * c.height * 0.5, r: 5 + Math.random() * 7, col: cols[k % cols.length], vy: 2.5 + Math.random() * 4.5, vx: -2.5 + Math.random() * 5, rot: Math.random() * 6.28, vr: -0.25 + Math.random() * 0.5 });
    var t0 = performance.now();
    (function frame(ts) {
      ctx.clearRect(0, 0, c.width, c.height);
      parts.forEach(function (p) { p.y += p.vy; p.x += p.vx; p.rot += p.vr; p.vy += 0.04; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.rot); ctx.fillStyle = p.col; ctx.fillRect(-p.r / 2, -p.r / 2, p.r, p.r * 0.6); ctx.restore(); });
      if (ts - t0 < 2800) requestAnimationFrame(frame); else if (c.parentNode) c.parentNode.removeChild(c);
    })(t0);
  }

  /* multiple choice quiz */
  var quizEl = d.getElementById("quiz");
  if (quizEl) {
    var data = [];
    try { data = JSON.parse(d.getElementById("quiz-data").textContent); } catch (e) {}
    var I18N = { letters: ["A", "B", "C", "D", "E", "F"], prog: "Question {i} of {n}", ok: "Correct.", no: "Not quite.", next: "Next question", res: "See your result", pass: "That is a passing score. You are ready, keep it up.", fail: "Below the 70 percent pass mark, review the notes and try again.", retry: "Try again" };
    try { var i18nEl = d.getElementById("quiz-i18n"); if (i18nEl) { var ov = JSON.parse(i18nEl.textContent); for (var k in ov) I18N[k] = ov[k]; } } catch (e) {}
    var i = 0, score = 0, answered = false;
    var card = d.getElementById("q-card"), qtext = d.getElementById("q-text"),
      opts = d.getElementById("q-opts"), fb = d.getElementById("q-fb"),
      next = d.getElementById("q-next"), pv = d.getElementById("q-prog"),
      bar = d.getElementById("q-bar"), result = d.getElementById("q-result"),
      progwrap = d.getElementById("q-progwrap");
    var letters = I18N.letters;
    function render() {
      answered = false;
      var it = data[i];
      qtext.textContent = it.q;
      opts.innerHTML = "";
      it.opts.forEach(function (o, idx) {
        var b = d.createElement("button");
        b.className = "q-opt";
        b.innerHTML = '<span class="q-let">' + letters[idx] + '</span><span class="q-otext">' + o.t.replace(/</g, "&lt;") + "</span>";
        b.addEventListener("click", function () { choose(idx, b); });
        opts.appendChild(b);
      });
      fb.style.display = "none"; fb.className = "q-fb";
      next.style.display = "none";
      pv.textContent = I18N.prog.replace("{i}", i + 1).replace("{n}", data.length);
      if (bar) bar.style.width = (i / data.length * 100) + "%";
    }
    function choose(idx, btn) {
      if (answered) return;
      answered = true;
      var it = data[i], correct = it.opts[idx].c;
      if (correct) score++;
      var buttons = slice(opts.querySelectorAll(".q-opt"));
      buttons.forEach(function (b, j) {
        b.classList.add("done");
        if (it.opts[j].c) b.classList.add("correct");
      });
      if (!correct) btn.classList.add("wrong");
      fb.style.display = "block";
      fb.className = "q-fb " + (correct ? "ok" : "no");
      fb.innerHTML = "<b>" + (correct ? I18N.ok : I18N.no) + "</b> " + it.why;
      next.style.display = "inline-flex";
      next.textContent = (i < data.length - 1) ? I18N.next : I18N.res;
      if (bar) bar.style.width = ((i + 1) / data.length * 100) + "%";
    }
    function showResult() {
      card.style.display = "none"; if (progwrap) progwrap.style.display = "none";
      result.style.display = "block";
      var pct = Math.round(score / data.length * 100);
      var pass = pct >= 70;
      var msg = pass ? I18N.pass : I18N.fail;
      result.innerHTML = '<div class="q-emoji">' + (pass ? "\uD83C\uDF89" : "\uD83D\uDCDA") + "</div>"
        + '<div class="q-score">' + score + " / " + data.length + '</div>'
        + '<div class="q-pct">' + pct + '%</div>'
        + '<p class="q-final">' + msg + "</p>"
        + '<button class="q-retry">' + I18N.retry + "</button>";
      if (pass) confetti();
      result.querySelector(".q-retry").addEventListener("click", function () {
        i = 0; score = 0; result.style.display = "none"; card.style.display = "";
        if (progwrap) progwrap.style.display = ""; render(); scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
      });
    }
    next.addEventListener("click", function () { if (i < data.length - 1) { i++; render(); } else showResult(); });
    render();
  }
})();
