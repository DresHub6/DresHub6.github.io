// Add your contact links between the quotes. Blank ones stay hidden.
// Anything you put here is public once the site is online.
const LINKS = {
  Email: "mailto:andreelder17@gmail.com",
  LinkedIn: "",  // e.g. "https://www.linkedin.com/in/your-name"
  GitHub: ""     // e.g. "https://github.com/your-name"
};

const contact = document.getElementById("contact");
for (const [label, url] of Object.entries(LINKS)) {
  if (!url) continue;
  const a = document.createElement("a");
  a.href = url;
  a.textContent = label === "Email" ? "Email: " + url.replace("mailto:", "") : label;
  contact.appendChild(a);
}

// Lab filters on the home page
const buttons = document.querySelectorAll(".filters button");
buttons.forEach(button => button.addEventListener("click", () => {
  buttons.forEach(b => b.setAttribute("aria-pressed", String(b === button)));
  document.querySelectorAll(".card").forEach(card => {
    card.hidden = button.dataset.f !== "all" && card.dataset.status !== button.dataset.f;
  });
}));

// Click a screenshot to enlarge it
const dialog = document.createElement("dialog");
const big = document.createElement("img");
dialog.appendChild(big);
document.body.appendChild(dialog);
dialog.addEventListener("click", () => dialog.close());
document.querySelectorAll("a.zoom").forEach(link => link.addEventListener("click", event => {
  if (event.ctrlKey || event.metaKey || event.shiftKey) return;
  event.preventDefault();
  big.src = link.href;
  big.alt = link.querySelector("img").alt;
  dialog.showModal();
}));
