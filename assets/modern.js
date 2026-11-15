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

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
