# Spendly — Expense Tracker

Smart expense tracker with AI-powered insights. Works as a phone app (PWA) and on any laptop/desktop via a web URL.

## Deploy to Vercel (free, 5 minutes)

### Step 1 — Get the code on GitHub
1. Go to [github.com](https://github.com) and sign up / log in
2. Click **New repository** → name it `spendly` → click **Create repository**
3. Upload all these files to the repo (drag & drop in the GitHub web UI):
   - `index.html`
   - `manifest.json`
   - `sw.js`
   - `vercel.json`
   - `icons/icon-192.png`
   - `icons/icon-512.png`

### Step 2 — Deploy on Vercel
1. Go to [vercel.com](https://vercel.com) and sign up with your GitHub account
2. Click **Add New → Project**
3. Find your `spendly` repo and click **Import**
4. Leave all settings as default → click **Deploy**
5. In ~30 seconds you'll get a live URL like `spendly.vercel.app`

That's it! Your app is now live on the internet.

---

## Install on your phone (after deploying)

### Android
1. Open your Vercel URL in Chrome
2. Tap the **⋮ menu** → **Add to Home screen**
3. Tap **Add** — the app icon appears on your home screen
4. It opens full-screen like a native app

### iPhone / iPad
1. Open your Vercel URL in Safari
2. Tap the **Share button** (box with arrow)
3. Scroll down and tap **Add to Home Screen**
4. Tap **Add** — the app icon appears

---

## Features
- 📊 Expense dashboard with donut & trend charts
- ➕ Add expenses with category picker
- 🗂️ Full transaction history
- ✨ AI insights powered by Claude (anomaly detection, savings tips)
- 📥 Export to CSV
- 💾 Data saved locally in your browser (localStorage)
- 📱 Works offline after first load

## Customise your API key
The app calls the Anthropic API for AI insights. To use your own key:
1. Get a key from [console.anthropic.com](https://console.anthropic.com)
2. For local development only: add `"x-api-key": "YOUR_KEY"` to the fetch headers in `index.html`
3. For production: use Vercel environment variables + a small serverless function to keep the key secret

---

## Local development (optional)
```bash
# Any static server works, e.g.:
npx serve .
# Then open http://localhost:3000
```
