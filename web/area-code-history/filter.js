const input = document.querySelector("#filter");
const entries = Array.from(document.querySelectorAll("tbody tr"), row => ({
  row,
  text: normalize(row.textContent),
}));

function normalize(value) {
  return value.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

function filter() {
  const words = normalize(input.value).trim().split(/\s+/);
  let count = 0;
  for (const entry of entries) {
    entry.row.hidden = !words.every(word => entry.text.includes(word));
    if (!entry.row.hidden) count++;
  }
  document.querySelector("#count").textContent = count
    ? `${count} matching ${count === 1 ? "event" : "events"}.`
    : "No events match. Try a three-digit code or a province name.";
}

document.querySelector("#filter-tools").hidden = false;
input.addEventListener("input", filter);
