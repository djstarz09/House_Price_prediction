# Bangalore House Price Prediction — Deployment

This project uses **GitHub Pages for the static frontend** and **Render for the Flask API**. The API loads the existing Scikit-learn model from `artifacts/`.

## 1. Important model compatibility note

The supplied pickle was serialized with scikit-learn **1.6.1**. Keep `scikit-learn==1.6.1` in `requirements.txt`; using a different version can break pickle loading. The project is configured for Python 3.11.9 on Render.

## 2. Deploy the backend to Render

1. Extract the ZIP and use the **contents of the `house` folder as the repository root** (so `client/`, `server/`, `artifacts/`, `requirements.txt` and `render.yaml` are at the top level).
2. Push the files to a GitHub repository.
3. In Render, choose **New + → Blueprint** and connect the repository, or create a Web Service manually.
4. For a manual service, use build command `pip install -r requirements.txt` and start command `gunicorn --chdir server server:app`.
5. Deploy. Open the service URL; it should return JSON with `status: ok`.

The included `render.yaml` assumes the contents of this folder are the repository root.

## 3. Connect the frontend to Render

Open `client/app.js` and replace:

```js
const API_BASE_URL = "https://YOUR-RENDER-SERVICE.onrender.com";
```

with your actual Render service URL, without a trailing slash. Commit and push the change.

## 4. Deploy the frontend to GitHub Pages

1. In GitHub, open the repository → **Settings → Pages**.
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. The included `.github/workflows/pages.yml` publishes only the `client/` directory.
4. Push to the `main` branch; open the **Actions** tab and wait for the Pages deployment workflow to finish.
5. Your site URL will appear under Settings → Pages.

## 5. Test

- Open the GitHub Pages URL.
- Confirm the location dropdown loads from Render.
- Enter square feet, BHK, bathrooms and location.
- Click **Estimate Price** and confirm the result appears.

## Notes

- Render free services may spin down after inactivity, so the first request can take a little time.
- The model predicts a price in **lakhs**, matching the original project. This is an estimate, not a formal property valuation.
- Do not expose private credentials in frontend JavaScript. No credentials are required for this model API.
- After deployment, consider replacing wildcard CORS with your exact GitHub Pages origin.
