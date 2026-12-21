# Adify Media website

Static multi-page website for **Adify Media** (adifymedia.in), a performance marketing agency.

Live: https://adify-media.vercel.app · Vercel project: `adify-media`

## Route map: code → GitHub → Vercel → live

```
Edit src/*.py, src/v5.css, src/v5.js
        │  git push to main
        ▼
GitHub repo (this repo, private)
        │  Vercel Git integration (automatic, on every push)
        ▼
Vercel build:  python3 src/build.py  →  dist/
        │
        ├─ push to main      → Production  (adifymedia.in, *.vercel.app)
        └─ push to any branch / PR → Preview URL (for review before going live)
```

No manual step is needed after setup: every push to `main` goes live in about a minute.

## Project layout

| Path | What it is |
|---|---|
| `src/common.py` | Business details (phone, WhatsApp, email, ₹49 Razorpay link), header, footer |
| `src/p_home.py` | Home page |
| `src/p_services.py`, `p_pricing.py`, `p_rest.py`, `p_new.py` | Services, pricing, work/about/FAQ/audit, book-call/contact/legal/404 |
| `src/ui.py` | Shared mockups and design pieces |
| `src/base.css` + `src/v5.css` | Styles (joined into `dist/css/site.css`) |
| `src/base.js` + `src/v5.js` | Scripts and animations (joined into `dist/js/site.js`) |
| `src/build.py` | Builds every page into `dist/` |
| `dist/` | Built site (committed as a fallback; Vercel rebuilds it) |
| `vercel.json` | Vercel build, output folder, headers |

## Change business details

Edit the top of `src/common.py`:

- `PHONE`, `PHONE_RAW` (WhatsApp number, digits only with 91)
- `EMAIL`, `CITY`
- `PAY49` (Razorpay Payment Page link for the ₹49 call)

Commit and push. The site updates by itself.

## Build locally

```
python3 src/build.py
open dist/index.html
```

## Environment switches

- `ADIFY_INDEX=1`: allow Google indexing. Leave it off until all demo content is replaced with real data.
- On Vercel (`VERCEL=1`), form submissions open WhatsApp with the filled details, so every lead lands in the business WhatsApp.
