// Set this to your deployed Render service URL (no trailing slash).
const API_BASE_URL = "https://house-price-prediction-api-ewpk.onrender.com";

function selectedValue(name) {
  const selected = document.querySelector(`input[name="${name}"]:checked`);
  return selected ? Number(selected.value) : null;
}

function showMessage(message, isError = false) {
  const result = document.getElementById("uiEstimatedPrice");
  result.textContent = message;
  result.classList.toggle("error", isError);
}

async function onClickedEstimatePrice() {
  const sqft = Number(document.getElementById("uiSqft").value);
  const bhk = selectedValue("uiBHK");
  const bathrooms = selectedValue("uiBathrooms");
  const location = document.getElementById("uiLocations").value;
  const button = document.querySelector(".submit");

console.log({
  sqft,
  bhk,
  bathrooms,
  location,
  areaElement: document.getElementById("uiSqft"),
  locationElement: document.getElementById("uiLocations"),
  selectedBHK: document.querySelector('input[name="uiBHK"]:checked'),
  selectedBathrooms: document.querySelector('input[name="uiBathrooms"]:checked')
});
  
  if (!Number.isFinite(sqft) || sqft <= 0 || !bhk || !bathrooms || !location) {
    showMessage("Please enter a valid area and select BHK, bathrooms and location.", true);
    return;
  }

  button.disabled = true;
  button.textContent = "Predicting...";
  showMessage("Getting your estimate...");

  try {
    const response = await fetch(`${API_BASE_URL}/predict_home_price`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ total_sqft: sqft, bhk, bath: bathrooms, location })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Prediction request failed.");
    showMessage(`Estimated price: ₹ ${Number(data.estimated_price).toLocaleString("en-IN")} Lakh`);
  } catch (error) {
    showMessage(`${error.message} Please check that the prediction service is running.`, true);
  } finally {
    button.disabled = false;
    button.textContent = "Estimate Price";
  }
}

async function onPageLoad() {
  const select = document.getElementById("uiLocations");
  try {
    const response = await fetch(`${API_BASE_URL}/get_location_names`);
    if (!response.ok) throw new Error("Could not load locations.");
    const data = await response.json();
    select.innerHTML = '<option value="" disabled selected>Choose a Location</option>';
    data.locations.forEach(location => {
      const option = document.createElement("option");
      option.value = location;
      option.textContent = location;
      select.appendChild(option);
    });
    showMessage("Enter property details to estimate the price.");
  } catch (error) {
    select.innerHTML = '<option value="" selected>Locations unavailable</option>';
    showMessage("Cannot connect to the prediction service. Check the API URL and backend deployment.", true);
  }
}

window.addEventListener("DOMContentLoaded", onPageLoad);
