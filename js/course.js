/* CoupeFab course layer: reading progress + current module in the sticky TOC, self-check quiz,
   and learning-path progress on the hub and path pages. Progress is kept in localStorage only
   (nothing is sent anywhere). Works without JS: TOC is a plain list, quiz answers sit in <details>. */
(function () {
  "use strict";
  var EN = (document.documentElement.lang || "").indexOf("en") === 0;
  var KEY = "cf-course:";
  function load(id) { try { return JSON.parse(localStorage.getItem(KEY + id)) || {}; } catch (e) { return {}; } }
  function save(id, d) { try { localStorage.setItem(KEY + id, JSON.stringify(d)); } catch (e) {} }
  function isDone(d) { return (d.p || 0) >= 0.9 || !!d.qp; }

  /* ---------- guide page ---------- */
  var art = document.querySelector("article[data-course]");
  if (art) {
    var gid = art.getAttribute("data-guide");
    var state = load(gid);
    art.classList.add("is-js");
    var body = art.querySelector(".guide-body");
    var toc = art.querySelector("[data-ctoc]");
    var det = toc && toc.querySelector("details");
    var bar = toc && toc.querySelector(".c-bar > span");
    var pctEl = toc && toc.querySelector("[data-pct]");
    var cur = toc && toc.querySelector(".c-toc-cur");
    var links = toc ? Array.prototype.slice.call(toc.querySelectorAll("a[href^='#']")) : [];
    var heads = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); });
    var nMods = toc ? toc.querySelectorAll("[data-toc-mod]").length : 0;
    var mq = window.matchMedia("(max-width: 1024px)");
    if (det && mq.matches) det.removeAttribute("open");
    if (det) det.addEventListener("click", function (e) { if (e.target.closest("a") && mq.matches) det.removeAttribute("open"); });
    var maxP = state.p || 0, tick = false;
    function update() {
      tick = false;
      if (!body) return;
      var r = body.getBoundingClientRect();
      var total = r.height - window.innerHeight * 0.6;
      var p = total > 0 ? Math.min(1, Math.max(0, -r.top / total)) : 0;
      if (bar) bar.style.transform = "scaleX(" + p.toFixed(4) + ")";
      if (pctEl) pctEl.textContent = Math.round(p * 100);
      var line = (parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--hdr")) || 60) * 16 / 16 + 140;
      var ci = -1;
      heads.forEach(function (h, i) { if (h && h.getBoundingClientRect().top < line) ci = i; });
      links.forEach(function (a, i) {
        a.classList.toggle("is-cur", i === ci);
        a.classList.toggle("is-done", a.hasAttribute("data-toc-mod") && (i < ci || p > 0.97));
        if (i === ci) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
      });
      if (cur) {
        var a = links[ci];
        cur.textContent = a ? (a.hasAttribute("data-toc-mod") ? (EN ? "Module " : "Module ") + a.getAttribute("data-toc-mod") + "/" + nMods + " · " : "") + a.querySelector(".c-tt").textContent
                            : (EN ? "Contents" : "Sommaire") + " · " + nMods + " modules";
      }
      if (p > maxP + 0.02 || (p >= 0.9 && maxP < 0.9)) {
        maxP = Math.max(maxP, p); state.p = Math.round(maxP * 100) / 100; state.t = Date.now(); save(gid, state);
      }
    }
    window.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener("resize", update);
    update();
    var h1 = art.querySelector("h1");
    state.u = location.pathname; state.h = h1 ? h1.textContent : ""; state.t = Date.now(); save(gid, state);
    try { localStorage.setItem(KEY + "last", gid); } catch (e) {}

    /* quiz */
    var quiz = art.querySelector("[data-quiz]");
    if (quiz) {
      quiz.classList.add("is-quiz");
      var check = quiz.querySelector("[data-quiz-check]"), reset = quiz.querySelector("[data-quiz-reset]"), score = quiz.querySelector(".c-quiz-score");
      var qs = Array.prototype.slice.call(quiz.querySelectorAll(".c-q"));
      check.hidden = false;
      check.addEventListener("click", function () {
        var ok = 0, answered = 0;
        qs.forEach(function (q) {
          var sel = q.querySelector("input:checked"), fb = q.querySelector(".c-fb"), why = q.querySelector(".c-why");
          q.querySelectorAll(".c-opt").forEach(function (l) { l.classList.remove("is-right", "is-wrong"); });
          if (!sel) { fb.hidden = false; fb.className = "c-fb no"; fb.textContent = EN ? "Pick an answer." : "Choisissez une réponse."; return; }
          answered++;
          var right = sel.hasAttribute("data-ok");
          if (right) ok++;
          sel.closest(".c-opt").classList.add(right ? "is-right" : "is-wrong");
          q.querySelector("input[data-ok]").closest(".c-opt").classList.add("is-right");
          fb.hidden = false; fb.className = "c-fb " + (right ? "ok" : "no");
          fb.textContent = right ? (EN ? "✓ Correct" : "✓ Bonne réponse") : (EN ? "✗ Not quite" : "✗ Pas tout à fait");
          why.open = true;
        });
        if (answered < qs.length) { score.className = "c-quiz-score"; score.textContent = EN ? "Answer every question first." : "Répondez à toutes les questions d’abord."; return; }
        var pass = ok === qs.length;
        score.className = "c-quiz-score" + (pass ? " ok" : "");
        score.textContent = (EN ? "Score: " : "Résultat : ") + ok + "/" + qs.length + (pass ? (EN ? " — lesson complete." : " — leçon complétée.") : "");
        state.q = ok + "/" + qs.length; if (pass) state.qp = 1; save(gid, state);
        reset.hidden = false;
      });
      reset.addEventListener("click", function () {
        qs.forEach(function (q) {
          q.querySelectorAll("input").forEach(function (i) { i.checked = false; });
          q.querySelectorAll(".c-opt").forEach(function (l) { l.classList.remove("is-right", "is-wrong"); });
          var fb = q.querySelector(".c-fb"); fb.hidden = true; q.querySelector(".c-why").open = false;
        });
        score.textContent = ""; reset.hidden = true;
        var f = quiz.querySelector("input"); if (f) f.focus();
      });
    }
  }

  /* ---------- hub + path pages: progress ---------- */
  function paint(container, ids, progEl) {
    var done = 0;
    ids.forEach(function (id) {
      var d = load(id), el = container.querySelector('[data-lesson="' + id + '"]');
      if (isDone(d)) { done++; if (el) el.classList.add("is-done"); }
    });
    if (progEl && done) {
      progEl.hidden = false;
      progEl.querySelector(".c-bar > span").style.transform = "scaleX(" + (done / ids.length).toFixed(3) + ")";
      progEl.querySelector(".c-path-pt").textContent = done + "/" + ids.length + (EN ? " done" : " terminées");
    }
    return done;
  }
  Array.prototype.slice.call(document.querySelectorAll(".c-path[data-lessons]")).forEach(function (card) {
    var ids = card.getAttribute("data-lessons").split(",");
    var done = paint(card, ids, card.querySelector(".c-path-prog"));
    if (done) {
      var next = ids.filter(function (id) { return !isDone(load(id)); })[0];
      var go = card.querySelector(".c-path-go"), a = next && card.ownerDocument.querySelector('[data-lesson="' + next + '"] a');
      go.textContent = done === ids.length ? (EN ? "Review the path →" : "Revoir le parcours →") : (EN ? "Continue →" : "Continuer →");
    }
  });
  var ph = document.querySelector("[data-path-page]");
  if (ph) {
    var ids = ph.getAttribute("data-lessons").split(",");
    var done = paint(document, ids, ph.querySelector(".c-path-prog"));
    var next = ids.filter(function (id) { return !isDone(load(id)); })[0];
    var go = ph.querySelector("[data-path-go]");
    if (done && next && go) {
      var a = document.querySelector('.c-syl[data-lesson="' + next + '"] h3 a');
      if (a) { go.href = a.getAttribute("href"); go.textContent = (EN ? "Continue: " : "Continuer : ") + a.textContent + " →"; }
    }
  }
  var resume = document.querySelector("[data-resume]");
  if (resume) {
    var last; try { last = localStorage.getItem(KEY + "last"); } catch (e) {}
    var d = last ? load(last) : null;
    if (d && d.u && d.h && !isDone(d)) {
      var ra = resume.querySelector("a");
      ra.href = d.u; ra.querySelector("strong").textContent = d.h;
      ra.querySelector("span").textContent = Math.round((d.p || 0) * 100) + (EN ? " % read · pick up where you left off →" : " % lu · reprendre où vous étiez →");
      resume.hidden = false;
    }
  }
  /* trade filter on the hub */
  var pchips = Array.prototype.slice.call(document.querySelectorAll("[data-pfilter]"));
  pchips.forEach(function (ch) {
    ch.addEventListener("click", function () {
      var v = ch.getAttribute("data-pfilter");
      pchips.forEach(function (o) { o.setAttribute("aria-pressed", o === ch ? "true" : "false"); });
      document.querySelectorAll(".c-path").forEach(function (c) { c.hidden = !(v === "all" || c.getAttribute("data-trade") === v); });
      document.querySelectorAll("[data-level-block]").forEach(function (b) { b.hidden = !b.querySelector(".c-path:not([hidden])"); });
    });
  });

  /* hub library on phones: show 3 guides per section, with a "show all" button.
     Clipping is turned off while a search or a hub chip filter is active. */
  var lib = document.querySelector(".c-lib");
  if (lib && window.matchMedia) {
    var fr = (document.documentElement.lang || "fr").indexOf("en") !== 0;
    lib.querySelectorAll(".hub-sec").forEach(function (sec) {
      var n = sec.querySelectorAll(".gcards>.gcard").length;
      if (n <= 3) { sec.classList.add("is-open"); return; }
      var b = document.createElement("button");
      b.type = "button"; b.className = "c-sec-more";
      b.textContent = (fr ? "Voir les " + n + " guides" : "Show all " + n + " guides");
      b.addEventListener("click", function () { sec.classList.add("is-open"); });
      sec.appendChild(b);
    });
    var gf = document.getElementById("guide-filter");
    var hubAll = true;
    function clip() { lib.classList.toggle("c-clip", !(gf && gf.value.trim()) && hubAll); }
    if (gf) gf.addEventListener("input", clip);
    document.querySelectorAll("[data-filter]").forEach(function (ch) {
      ch.addEventListener("click", function () { hubAll = ch.getAttribute("data-filter") === "all"; clip(); });
    });
    clip();
  }
})();
