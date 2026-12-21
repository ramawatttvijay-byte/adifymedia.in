# Adify Media website: manual deploy guide

Free domain use hoga: `your-project-name.vercel.app`. Koi custom domain nahi chahiye.

Do zip files hain:

| File | Kis kaam ki |
|---|---|
| `adify-website-github-project.zip` | Poora project (source code + built site + `vercel.json`). GitHub par upload karke Vercel se import karne ke liye. |
| `adify-website-ready-to-upload.zip` | Sirf ready website (HTML, CSS, JS). Seedha upload karke live karne ke liye, bina GitHub ke. |

---

## Tarika 1: GitHub par code daalo, phir Vercel se import (recommended)

Isme ek baar setup ke baad har change automatic live hota hai.

### Step A: GitHub par repo banao

1. https://github.com/new kholo.
2. Repository name: `adify-media-website` (ya koi bhi naam).
3. Private chuno. "Add a README" par tick **mat** lagao.
4. **Create repository** dabao.

### Step B: Files upload karo

1. `adify-website-github-project.zip` ko apne laptop par **unzip** karo (double-click). Ek folder `adify-media-website` banega.
2. GitHub repo page par **"uploading an existing file"** link dabao.
3. `adify-media-website` folder ke **andar** ki saari cheezein (`src`, `dist`, `vercel.json`, `README.md`, `.gitignore`, ye guide) select karke browser mein drag karo.
   - Folder ko nahi, uske andar ki files aur folders ko drag karna hai, taaki `vercel.json` repo ke sabse upar rahe.
   - `.gitignore` Mac par chhupi file hoti hai. Finder mein `Cmd + Shift + .` dabakar dikha sakte ho. Ye na bhi jaaye to deploy par koi farak nahi padega.
4. Neeche **Commit changes** dabao.

### Step C: Vercel se import karo

1. https://vercel.com/new kholo aur GitHub se login karo.
2. "Import Git Repository" list mein `adify-media-website` ke saamne **Import** dabao.
   - Repo na dikhe to "Adjust GitHub App Permissions" se is repo ko allow karo.
3. Settings ko waise hi rehne do. `vercel.json` sab khud set kar deta hai:
   - Framework Preset: **Other**
   - Build Command: `python3 src/build.py` (vercel.json se aata hai)
   - Output Directory: `dist` (vercel.json se aata hai)
   - Root Directory: `./`
4. **Deploy** dabao. Lagbhag 1 minute mein link milega, jaise `adify-media-website.vercel.app`.

### Iske baad

GitHub par koi bhi file badlo aur commit karo, Vercel khud naya version live kar dega. Manually kuch nahi karna.

---

## Tarika 2: Sirf zip se direct live (bina GitHub ke)

### Option 2a: Vercel CLI se (Mac Terminal)

1. `adify-website-ready-to-upload.zip` unzip karo. Ek folder `adify-website` banega.
2. Terminal kholo aur ye chalao:
   ```
   npm i -g vercel
   cd ~/Downloads/adify-website
   vercel --prod
   ```
3. Pehli baar login poochega (email ya GitHub). Phir har sawaal par Enter dabate jao.
4. End mein live link milega: `xxxx.vercel.app`.

### Option 2b: Netlify Drop (sabse aasaan, drag and drop)

1. https://app.netlify.com/drop kholo.
2. Unzip kiya hua `adify-website` folder browser mein drag karo.
3. Turant `xxxx.netlify.app` link mil jaayega.

---

## Business details badalna

`src/common.py` file ke upar:

- `PHONE` aur `PHONE_RAW`: WhatsApp number (PHONE_RAW mein sirf digits, 91 ke saath)
- `EMAIL`, `CITY`
- `PAY49`: Razorpay ₹49 Payment Page link

Tarika 1 mein ye file GitHub par edit karke commit karo, site khud update ho jaayegi.

## Forms

Vercel par form bharne se WhatsApp khulta hai, aur lead ki saari details pehle se bhari hoti hain.
