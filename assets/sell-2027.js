// /sell-2027/ : two-step form and ad tracking by link only (no cookies, no pixel).
// Loads before site.js, which validates the form and sends the lead.
(() => {
  const form = document.querySelector(".lp-form");
  if (!form) return;
  const one = form.querySelector(".step1"), two = form.querySelector(".step2");
  const addr = form.querySelector('[name="address"]'), err1 = form.querySelector("[data-err1]");

  // Which ad or post sent them, read from the link (utm_source / utm_campaign / utm_content).
  const q = new URLSearchParams(location.search);
  const from = ["utm_source", "utm_campaign", "utm_content"].map(k => q.get(k)).filter(Boolean).join(" / ").slice(0, 120);
  form.querySelector('[name="campaign"]').value = from || (q.has("fbclid") ? "Facebook or Instagram" : "");

  const next = () => {
    if (!addr.value.trim()) {
      err1.textContent = "Please add your home's address so I can look up the right sales.";
      err1.hidden = false; addr.focus(); return;
    }
    err1.hidden = true; one.hidden = true; two.hidden = false;
    form.querySelector('[name="name"]').focus({preventScroll: true});
    if (form.getBoundingClientRect().top < 0) form.scrollIntoView();
  };
  form.querySelector("[data-next]").addEventListener("click", next);
  form.querySelector("[data-back]").addEventListener("click", () => { two.hidden = true; one.hidden = false; addr.focus({preventScroll: true}); });
  // On phones, keep the call bar out of the way while the form is on screen.
  const bar = document.querySelector(".callcard");
  if (bar && "IntersectionObserver" in window) {
    bar.classList.add("lp-wait");
    new IntersectionObserver(([x]) => bar.classList.toggle("lp-wait", x.isIntersecting)).observe(document.getElementById("start"));
  }
  // Enter on step one moves on instead of sending.
  document.addEventListener("submit", e => {
    if (e.target === form && !one.hidden && one.isConnected) { e.preventDefault(); e.stopPropagation(); next(); }
  }, true);
})();
