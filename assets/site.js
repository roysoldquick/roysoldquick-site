// roysoldquick.com: menu, dropdowns, call card and every lead form.
// All forms post to the same Zapier webhook, which creates the lead in Follow Up Boss.
const LEAD_WEBHOOK = "https://hooks.zapier.com/hooks/catch/29074296/41iv8as/";

// ----- menu + dropdowns -----
const menuBtn = document.querySelector(".menu-btn");
const menu = document.getElementById("menu");
if (menuBtn && menu) {
  menuBtn.addEventListener("click", () => {
    const open = menuBtn.getAttribute("aria-expanded") !== "true";
    menuBtn.setAttribute("aria-expanded", open);
    menu.classList.toggle("open", open);
    document.body.style.overflow = open ? "hidden" : "";
  });
  menu.querySelectorAll('a[href^="#"], a[href^="/#"]').forEach(a => a.addEventListener("click", () => {
    menuBtn.setAttribute("aria-expanded", "false"); menu.classList.remove("open"); document.body.style.overflow = "";
  }));
}
document.querySelectorAll(".dd > button").forEach(btn => {
  btn.addEventListener("click", () => {
    const li = btn.parentElement, open = !li.classList.contains("open");
    document.querySelectorAll(".dd.open").forEach(d => { if (d !== li) { d.classList.remove("open"); d.firstElementChild.setAttribute("aria-expanded", "false"); } });
    li.classList.toggle("open", open);
    btn.setAttribute("aria-expanded", open);
  });
});
document.addEventListener("click", e => {
  if (!e.target.closest(".dd")) document.querySelectorAll(".dd.open").forEach(d => { d.classList.remove("open"); d.firstElementChild.setAttribute("aria-expanded", "false"); });
});
document.addEventListener("keydown", e => {
  if (e.key === "Escape") document.querySelectorAll(".dd.open").forEach(d => { d.classList.remove("open"); d.firstElementChild.setAttribute("aria-expanded", "false"); d.firstElementChild.focus(); });
});

// ----- floating call / text card -----
const card = document.querySelector(".callcard");
if (card) {
  let hidden = false;
  try { hidden = sessionStorage.getItem("rq-card") === "hidden"; } catch (_) {}
  if (hidden && window.innerWidth > 640) card.classList.add("hide");
  const reveal = () => { if (window.scrollY > 420 || window.innerWidth <= 640) card.classList.add("show"); };
  reveal();
  window.addEventListener("scroll", reveal, {passive: true});
  card.querySelector(".cc-close").addEventListener("click", () => {
    card.classList.add("hide");
    try { sessionStorage.setItem("rq-card", "hidden"); } catch (_) {}
  });
}

// ----- "Ask about this property" buttons fill the contact form -----
document.querySelectorAll("[data-ask]").forEach(b => b.addEventListener("click", () => {
  const form = document.querySelector("#contact form");
  if (!form) return;
  const msg = form.querySelector('[name="message"]'), type = form.querySelector('[name="looking_to"]');
  if (type) type.value = "Buy";
  if (msg) msg.value = "I'd like more information about " + b.dataset.ask + ".";
  document.getElementById("contact").scrollIntoView({behavior: "smooth"});
  setTimeout(() => form.querySelector('[name="name"]').focus({preventScroll: true}), 600);
}));

// ----- "Why didn't it sell?" reason buttons -----
const reasons = document.querySelectorAll(".reason");
reasons.forEach(b => b.addEventListener("click", () => {
  reasons.forEach(x => x.setAttribute("aria-pressed", x === b));
  document.querySelectorAll(".reason-field").forEach(f => f.value = b.dataset.reason);
  const p = document.querySelector(".picked");
  if (p) p.textContent = "You picked: " + b.querySelector("strong").textContent + ". Tell me a little more below.";
  const form = document.querySelector(".reason-field")?.closest("form");
  if (form) form.scrollIntoView({behavior: "smooth", block: "center"});
}));

// ----- lead forms -----
const LABELS = {looking_to: "Looking to", timeline: "Timeline", reason: "Why it didn't sell", contact_pref: "Contact preference",
  area: "Area", budget: "Budget", beds: "Beds", also_selling: "Also needs to sell", campaign: "Came from"};

document.querySelectorAll("form[data-lead]").forEach(form => {
  const err = form.querySelector(".err");
  form.addEventListener("submit", async e => {
    e.preventDefault();
    const d = Object.fromEntries(new FormData(form));
    const t = k => (d[k] || "").toString().trim();
    const problems = [];
    if (!t("name")) problems.push("your name");
    if (!t("phone") && !t("email")) problems.push("a phone number or email");
    if (form.querySelector('[name="address"][required]') && !t("address")) problems.push("the property address");
    if (problems.length) { err.textContent = "Please add " + problems.join(" and ") + " so I can reach you."; err.hidden = false; return; }
    err.hidden = true;
    if (t("website")) { form.replaceChildren(); return; }
    const source = form.dataset.source || "Website";
    const textOk = d.sms_consent === "yes" && t("phone");
    const parts = t("name").split(/\s+/);
    const lines = ["Form: " + source, "Page: " + document.title];
    Object.keys(LABELS).forEach(k => { if (t(k)) lines.push(LABELS[k] + ": " + t(k)); });
    if (t("address")) lines.push("Property: " + t("address"));
    if (t("message")) lines.push("Message: " + t("message"));
    lines.push(textOk ? "Text consent: YES, checked the texting box on " + new Date().toLocaleString("en-US", {timeZone: "America/Los_Angeles"}) + " PT" : "Text consent: NO, do not text");
    const tags = [source];
    if (t("looking_to")) tags.push("Website - " + t("looking_to"));
    if (/Home Value|Didn't Sell|San Clemente|Dana Point|San Juan|Mission Viejo|Laguna Niguel|Irvine|Orange|Sell 2027/.test(source)) tags.push("Website - Seller");
    if (/Didn't Sell/.test(source)) tags.push("Website - Expired");
    // Follow Up Boss files "Seller Inquiry" as a Seller and "General Inquiry" as a Buyer.
    const buyer = /Home Search/.test(source) || ["Buy", "Something else"].includes(t("looking_to"));
    const payload = {
      event_type: buyer ? "General Inquiry" : "Seller Inquiry",
      first_name: parts[0], last_name: parts.slice(1).join(" "),
      email: t("email"), phone: t("phone"), address: t("address"),
      source: "roysoldquick.com", tags: tags.join(", "), summary: lines.join("\n"), page: location.href
    };
    const btn = form.querySelector('button[type="submit"]');
    if (btn) { btn.disabled = true; btn.textContent = "Sending…"; }
    try { await fetch(LEAD_WEBHOOK, {method: "POST", mode: "no-cors", body: new URLSearchParams(payload)}); } catch (_) {}
    const box = document.createElement("div");
    box.className = "thanks"; box.setAttribute("role", "status");
    box.innerHTML = "<h3></h3><p></p>";
    box.querySelector("h3").textContent = "Thank you, " + parts[0] + ".";
    box.querySelector("p").textContent = "Your message is on its way. I'll be in touch shortly. — Roy";
    form.replaceChildren(box);
  });
});
