const form = document.getElementById("valuation-form");
const brandSelect = document.getElementById("brand-select");
const modelSelect = document.getElementById("model-select");
const yearInput = document.getElementById("year-input");
const conditionSelect = document.getElementById("condition-select");
const fuelSelect = document.getElementById("fuel-select");
const citySelect = document.getElementById("city-select");
const kmInput = document.getElementById("km-input");
const saleSelect = document.getElementById("sale-select");
const estimateBtn = document.getElementById("estimate-btn");

const placeholderState = document.getElementById("placeholder-state");
const resultState = document.getElementById("result-state");
const errorState = document.getElementById("error-state");

const resLakh = document.getElementById("res-lakh");
const resPkr = document.getElementById("res-pkr");
const resMaeBand = document.getElementById("res-mae-band");
const resMarketBand = document.getElementById("res-market-band");
const resSummary = document.getElementById("res-summary");
const resWarning = document.getElementById("res-warning");

let brandModelsMap = {};

function populateSelect(selectEl, items, preferred) {
  selectEl.innerHTML = items
    .map((item) => `<option value="${escapeHtml(item)}">${escapeHtml(item)}</option>`)
    .join("");
  if (preferred && items.includes(preferred)) {
    selectEl.value = preferred;
  } else if (items.length > 0) {
    selectEl.value = items[0];
  }
}

function escapeHtml(str) {
  return String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function syncModelsForBrand(brand, preferredModel = null) {
  const models = brandModelsMap[brand] || [];
  populateSelect(modelSelect, models, preferredModel);
}

function showError(msg) {
  resultState.classList.add("hidden");
  placeholderState.classList.add("hidden");
  errorState.textContent = msg;
  errorState.classList.remove("hidden");
}

function clearError() {
  errorState.classList.add("hidden");
  errorState.textContent = "";
}

async function initOptions() {
  try {
    const res = await fetch("/api/options");
    if (!res.ok) throw new Error("Unable to load Royal Wheels options.");
    const data = await res.json();

    brandModelsMap = data.brand_models || {};
    populateSelect(brandSelect, data.brands || [], "Honda");
    syncModelsForBrand(brandSelect.value, "Civic VTi Oriel Prosmatec");

    populateSelect(conditionSelect, data.conditions || ["Used", "New"], "Used");
    populateSelect(fuelSelect, data.fuels || ["Petrol", "CNG"], "Petrol");
    populateSelect(citySelect, data.cities || ["Lahore", "Karachi", "Islamabad"], "Lahore");
    populateSelect(saleSelect, data.sale_types || ["Cash", "Installment/Leasing"], "Cash");

    yearInput.min = data.year_min ?? 1995;
    yearInput.max = data.year_max ?? 2020;
    kmInput.min = data.km_min ?? 1;
    kmInput.max = data.km_max ?? 400000;
  } catch (err) {
    showError(err.message || "Failed to connect to Royal Wheels API.");
  }
}

brandSelect.addEventListener("change", () => {
  syncModelsForBrand(brandSelect.value);
});

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  clearError();

  const payload = {
    brand: brandSelect.value,
    model: modelSelect.value,
    year: Number(yearInput.value),
    condition: conditionSelect.value,
    fuel: fuelSelect.value,
    registered_city: citySelect.value,
    kms_driven: Number(kmInput.value),
    sale_type: saleSelect.value,
  };

  estimateBtn.disabled = true;
  estimateBtn.querySelector("span").textContent = "Calculating...";

  try {
    const res = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await res.json();
    if (!res.ok) {
      const detail = Array.isArray(data.detail)
        ? data.detail.map((d) => d.msg).join("; ")
        : data.detail || "Invalid vehicle parameters.";
      throw new Error(detail);
    }

    placeholderState.classList.add("hidden");
    resLakh.textContent = `${data.estimate_lakh.toFixed(2)} Lakh`;
    resPkr.textContent = `${data.currency} ${data.estimate_pkr.toLocaleString()}`;
    resMaeBand.textContent = `${data.range_lakh[0].toFixed(2)} – ${data.range_lakh[1].toFixed(2)} Lakh (±${data.mae_lakh})`;

    if (Array.isArray(data.market_band_lakh) && data.market_band_lakh.length === 2) {
      resMarketBand.textContent = `${data.market_band_lakh[0].toFixed(1)} – ${data.market_band_lakh[1].toFixed(1)} Lakh (${data.sample_listings} ads)`;
    } else {
      resMarketBand.textContent = "Brand reference";
    }

    resSummary.textContent = `${payload.year} ${payload.brand} ${payload.model} · ${payload.condition} · ${payload.fuel} · ${payload.registered_city} · ${payload.kms_driven.toLocaleString()} km · ${payload.sale_type}`;

    if (data.warning) {
      resWarning.textContent = data.warning;
      resWarning.classList.remove("hidden");
    } else {
      resWarning.textContent = "";
      resWarning.classList.add("hidden");
    }

    resultState.classList.remove("hidden");
  } catch (err) {
    showError(err.message || "Could not complete valuation.");
  } finally {
    estimateBtn.disabled = false;
    estimateBtn.querySelector("span").textContent = "Calculate Royal Valuation";
  }
});

initOptions();
