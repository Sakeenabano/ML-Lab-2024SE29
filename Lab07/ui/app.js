const API_BASE = "/api";
const form = document.querySelector("#predict-form");
const modelSelect = document.querySelector("#model");
const yearSelect = document.querySelector("#year");
const status = document.querySelector("#status");
const result = document.querySelector("#result");
const submit = document.querySelector("#submit");

async function loadOptions() {
  status.textContent = "Loading supported vehicle options…";
  modelSelect.disabled = true;
  yearSelect.disabled = true;
  try {
    const response = await fetch(`${API_BASE}/options`);
    if (!response.ok) throw new Error(`Options endpoint returned ${response.status}`);
    const options = await response.json();
    modelSelect.replaceChildren();
    options.brand_model_choices.forEach((name) => modelSelect.add(new Option(name, name)));
    yearSelect.replaceChildren();
    for (let year = options.year_max; year >= options.year_min; year--) {
      yearSelect.add(new Option(String(year), String(year)));
    }
    yearSelect.value = String(Math.min(2014, options.year_max));
    modelSelect.disabled = false;
    yearSelect.disabled = false;
    status.textContent = "";
  } catch (error) {
    modelSelect.replaceChildren(new Option("Vehicle options unavailable", ""));
    status.textContent = `Could not load vehicle options from the API (${error.message}). Check /api/health and deployment logs.`;
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  status.textContent = "";
  result.hidden = true;
  submit.disabled = true;
  submit.innerHTML = "Estimating…";
  try {
    const payload = {
      model: modelSelect.value,
      fuel: document.querySelector("#fuel").value,
      year: Number(yearSelect.value),
      km: Number(document.querySelector("#km").value)
    };
    const response = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(data.detail || `Prediction endpoint returned ${response.status}`);
    document.querySelector("#price").textContent = new Intl.NumberFormat("en-PK", {
      style: "currency", currency: "PKR", maximumFractionDigits: 0
    }).format(data.estimate_pkr);
    document.querySelector("#price-lakh").textContent = `${Number(data.estimate_lakh).toFixed(2)} lakh`;
    document.querySelector("#warning").textContent = data.warning || "";
    result.hidden = false;
  } catch (error) {
    status.textContent = error.message;
  } finally {
    submit.disabled = false;
    submit.innerHTML = 'Estimate price <span>↗</span>';
  }
});
loadOptions();
