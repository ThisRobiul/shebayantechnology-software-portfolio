const filters = document.querySelector(".filters");
const cards = [...document.querySelectorAll(".card")];
const count = document.querySelector("[data-count]");
if (filters && count) {
  filters.hidden = false;
  filters.addEventListener("click", (event) => {
    const selected = event.target.closest("button");
    if (!selected) return;
    const category = selected.dataset.category;
    for (const filter of filters.querySelectorAll("button")) {
      filter.setAttribute("aria-pressed", String(filter === selected));
    }
    for (const card of cards) {
      card.hidden = category !== "all" && card.dataset.category !== category;
    }
    const visible = cards.filter((card) => !card.hidden).length;
    count.textContent = visible + (visible === 1 ? " case study" : " case studies");
  });
}
