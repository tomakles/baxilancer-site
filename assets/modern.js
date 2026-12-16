// BAXILANCER – small interaction layer (scroll reveal, pointer spotlight, FAQ accordion).
// Everything here is progressive enhancement: without it the pages render as plain static HTML.
(function () {
  "use strict";

  var root = document.documentElement;
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function init() {
    root.classList.add("m-js");
    progressBar();
    faqAccordion();
    storeLinks();
    engagement();
    if (!reduceMotion) {
      reveal();
      spotlight();
    }
  }

  // Thin progress bar along the top edge
  function progressBar() {
    var bar = document.createElement("div");
    bar.className = "m-progress";
    bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);

    var ticking = false;
    function update() {
      ticking = false;
      var max = root.scrollHeight - window.innerHeight;
      bar.style.transform = "scaleX(" + (max > 0 ? Math.min(1, window.scrollY / max) : 0) + ")";
    }
    window.addEventListener("scroll", function () {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(update);
      }
    }, { passive: true });
    update();
  }

  // Fade sections in as they scroll into view; siblings in a grid are staggered
  function reveal() {
    if (!("IntersectionObserver" in window)) return;

    var selector = [
      "main .section > h2",
      "main .section > p",
      "main .grid > .card",
      "main .pricing-box",
      "main .faq-list",
      "main .item",
      "main .box",
      "main .callout",
      "main .key-takeaway",
      "main .comparison-table",
      "main .step"
    ].join(",");

    var items = Array.prototype.slice.call(document.querySelectorAll(selector));
    if (!items.length) return;

    var viewport = window.innerHeight;
    items.forEach(function (el) {
      // Leave what is already on screen alone so nothing flashes on load
      if (el.getBoundingClientRect().top < viewport * 0.92) return;
      el.classList.add("m-reveal");
      if (el.parentElement && el.parentElement.classList.contains("grid")) {
        var index = Array.prototype.indexOf.call(el.parentElement.children, el);
        el.style.setProperty("--m-delay", (index % 3) * 90 + "ms");
      }
    });

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var el = entry.target;
        observer.unobserve(el);
        el.classList.add("is-in");
        setTimeout(function () { el.classList.add("is-done"); }, 1100);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });

    items.forEach(function (el) {
      if (el.classList.contains("m-reveal")) observer.observe(el);
    });
  }

  // Pointer-following glow on the hero and on cards
  function spotlight() {
    if (!window.matchMedia || !window.matchMedia("(hover: hover)").matches) return;

    var header = document.querySelector("header");
    if (header) {
      header.addEventListener("pointermove", function (e) {
        var r = header.getBoundingClientRect();
        header.style.setProperty("--mx", e.clientX - r.left + "px");
        header.style.setProperty("--my", e.clientY - r.top + "px");
      }, { passive: true });
    }

    document.addEventListener("pointermove", function (e) {
      var card = e.target && e.target.closest ? e.target.closest(".grid .card") : null;
      if (!card) return;
      var r = card.getBoundingClientRect();
      card.style.setProperty("--cx", e.clientX - r.left + "px");
      card.style.setProperty("--cy", e.clientY - r.top + "px");
    }, { passive: true });
  }

  // Turn the static FAQ list into an accordion (first answer starts open)
  function faqAccordion() {
    var faqItems = document.querySelectorAll(".faq-list .faq-item");
    Array.prototype.forEach.call(faqItems, function (item, i) {
      var heading = item.querySelector("h3");
      if (!heading) return;

      var body = document.createElement("div");
      body.className = "m-faq-body";
      var inner = document.createElement("div");
      body.appendChild(inner);
      while (heading.nextSibling) inner.appendChild(heading.nextSibling);
      item.appendChild(body);

      var id = "m-faq-" + i;
      body.id = id;
      heading.setAttribute("role", "button");
      heading.setAttribute("tabindex", "0");
      heading.setAttribute("aria-controls", id);

      function set(open) {
        item.classList.toggle("is-open", open);
        heading.setAttribute("aria-expanded", open ? "true" : "false");
      }
      set(i === 0);

      heading.addEventListener("click", function () {
        set(!item.classList.contains("is-open"));
      });
      heading.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          set(!item.classList.contains("is-open"));
        }
      });
    });
  }

  // Anonymous counter (no cookies, no IP, no consent needed): one row per page view and per store click with the visit's
  // source, so e-mail and social visits show up even when the visitor ignores the cookie banner. Insert-only table.
  var BX_COUNT_URL = "https://yvtupqfrmhtrfjuuevjf.supabase.co/rest/v1/web_events";
  var BX_COUNT_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inl2dHVwcWZybWh0cmZqdXVldmpmIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTY4NTYzMDYsImV4cCI6MjA3MjQzMjMwNn0.8kdsZjuUN3IG1W0PvbdBhHpwHXw77TpPm4GKcfZ_ry4"; // public anon key (role anon, insert-only on this table)
  function bxCount(row) {
    try {
      if (/^(localhost|127\.0\.0\.1)$/.test(window.location.hostname)) return;
      row.path = String(window.location.pathname || "/").slice(0, 200);
      row.lang = String(document.documentElement.lang || "").slice(0, 5);
      fetch(BX_COUNT_URL, {
        method: "POST",
        keepalive: true,
        headers: { "apikey": BX_COUNT_KEY, "Authorization": "Bearer " + BX_COUNT_KEY, "Content-Type": "application/json", "Prefer": "return=minimal" },
        body: JSON.stringify(row)
      }).catch(function () {});
    } catch (e) {}
  }

  window.bxCount = bxCount;

  // Store links say where the visitor came from: Google Play's acquisition report counts installs per utm_source (from the
  // referrer parameter), and Analytics gets a store_click event per click (App Store too). The source is the page's utm_*
  // parameters (kept for the whole visit, e.g. the Instagram bio link), else the referring site, else "website".
  function storeLinks() {
    var KEY = "bx-utm";
    var clean = function (v) { return String(v || "").replace(/[^A-Za-z0-9._-]/g, "").slice(0, 60); };
    var utm = null;
    try {
      var q = new URLSearchParams(window.location.search);
      if (q.get("utm_source")) {
        utm = { source: q.get("utm_source"), medium: q.get("utm_medium"), campaign: q.get("utm_campaign") };
        sessionStorage.setItem(KEY, JSON.stringify(utm));
      } else {
        utm = JSON.parse(sessionStorage.getItem(KEY) || "null");
      }
    } catch (e) {
      utm = null;
    }
    if (!utm || !clean(utm.source)) {
      var ref = "";
      try {
        ref = document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, "") : "";
      } catch (e) {
        ref = "";
      }
      utm = ref && ref !== window.location.hostname.replace(/^www\./, "")
        ? { source: ref, medium: "referral", campaign: "" }
        : { source: "website", medium: "web", campaign: "" };
    }
    var src = clean(utm.source) || "website";
    var med = clean(utm.medium) || "web";
    var camp = clean(utm.campaign);
    bxCount({ event: "view", source: src, medium: med, campaign: camp });
    var links = document.querySelectorAll('a[href*="play.google.com/store/apps/details"], a[href*="apps.apple.com/"]');
    Array.prototype.forEach.call(links, function (a) {
      var isPlay = a.href.indexOf("play.google.com") !== -1;
      if (isPlay && a.href.indexOf("referrer=") === -1) {
        var r = "utm_source=" + src + "&utm_medium=" + med + (camp ? "&utm_campaign=" + camp : "");
        a.href += (a.href.indexOf("?") === -1 ? "?" : "&") + "referrer=" + encodeURIComponent(r);
      }
      a.addEventListener("click", function () {
        bxCount({ event: "store_click", source: src, medium: med, campaign: camp, store: isPlay ? "android" : "ios" });
        if (typeof window.gtag === "function") {
          window.gtag("event", "store_click", {
            store: isPlay ? "google_play" : "app_store",
            traffic_source: src,
            traffic_medium: med,
            traffic_campaign: camp,
            link_page: window.location.pathname
          });
        }
      });
    });
  }

  // Card loops: load and play only while on screen (saves data on phones), pause when scrolled away.
  // Engagement counter (same anonymous table, no cookies): scroll depth 25/50/75/100 %, each section seen for 1 s,
  // and each card loop watched for 2 s. Each fires at most once per page view.
  function engagement() {
    var sent = {};
    function once(event, detail) {
      var k = event + ":" + detail;
      if (sent[k]) return;
      sent[k] = 1;
      bxCount({ event: event, detail: String(detail).slice(0, 40) });
    }
    function depth() {
      var doc = document.documentElement;
      var max = Math.max(doc.scrollHeight - window.innerHeight, 1);
      var pct = (window.scrollY || doc.scrollTop || 0) / max * 100;
      [25, 50, 75, 100].forEach(function (d) { if (pct >= d - 2) once("scroll", d); });
    }
    var ticking = false;
    window.addEventListener("scroll", function () {
      if (ticking) return;
      ticking = true;
      setTimeout(function () { ticking = false; depth(); }, 400);
    }, { passive: true });
    if (!("IntersectionObserver" in window)) return;
    var timers = new WeakMap();
    function watch(nodes, ratio, ms, fire, onIn, onOut) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            if (onIn) onIn(e.target);
            timers.set(e.target, setTimeout(function () { fire(e.target); }, ms));
          } else {
            clearTimeout(timers.get(e.target));
            if (onOut) onOut(e.target);
          }
        });
      }, { threshold: ratio });
      Array.prototype.forEach.call(nodes, function (n) { io.observe(n); });
    }
    watch(document.querySelectorAll("[data-sec]"), 0.3, 1000, function (el) { once("section", el.getAttribute("data-sec")); });
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    watch(document.querySelectorAll("video.card-loop"), 0.6, 2000,
      function (v) { once("video", v.getAttribute("data-loop")); },
      function (v) { if (!reduce) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } },
      function (v) { v.pause(); });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
