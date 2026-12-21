# Adify Media — Backend setup (Phase 1)

Website ke saare forms ab leads ko **database (Supabase)** mein save karte hain, team ko **alert** bhejte hain,
aur ₹49 call ke liye **Razorpay checkout** khulta hai. Leads dekhne ke liye **/admin** page hai.

## Kya kya bana hai

| Cheez | Kahan | Kaam |
|---|---|---|
| Lead API | `/api/lead` | Har form (enquiry, contact, audit, book-call) ki lead DB mein. Same number 10 min mein dobara aaye to duplicate nahi banti. UTM / fbclid / gclid bhi save. |
| ₹49 order | `/api/pay/order` | Booking ke liye Razorpay order banata hai. |
| Payment verify | `/api/pay/verify` | Checkout ke baad signature check karke booking "paid" karta hai. |
| Webhook | `/api/pay/webhook` | Backup: browser band ho jaye to bhi Razorpay se payment update aata hai. |
| Health | `/api/health` | Kaun si service on hai, dikhata hai (values nahi). |
| Admin | `/admin` | Login, lead list, stage change, notes, follow-up date, WhatsApp/Call button, CSV export. |

Agar API fail ho jaye to form khud WhatsApp par lead bhej deta hai, isliye lead kabhi miss nahi hoti.

## Vercel Environment Variables

Vercel → Project → Settings → Environment Variables. Values kabhi code/GitHub mein mat daalna.

| Key | Zaroori? | Kahan se milega |
|---|---|---|
| `ADIFY_SERVER_SECRET` | Haan | Claude se private mein lo (adify-media project mein pehle se set hai). |
| `RAZORPAY_KEY_ID` | ₹49 ke liye | Razorpay Dashboard → Account & Settings → API Keys |
| `RAZORPAY_KEY_SECRET` | ₹49 ke liye | Same jagah (sirf ek baar dikhta hai) |
| `RAZORPAY_WEBHOOK_SECRET` | Recommended | Razorpay → Webhooks → Add: URL `https://<your-site>/api/pay/webhook`, events `payment.captured`, `order.paid`, apna secret likho |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | Alert (sabse aasaan, free) | Telegram @BotFather se bot banao; chat id @userinfobot se |
| `RESEND_API_KEY`, `ALERT_EMAIL_TO`, `ALERT_EMAIL_FROM` | Email alert (optional) | resend.com (free 3000/month) |
| `WA_TOKEN`, `WA_PHONE_ID`, `WA_TEAM_NUMBER`, `WA_TEMPLATE` | WhatsApp alert (optional) | Meta WhatsApp Cloud API. Template ke 4 variables: name, phone, service, page |

Env var add karne ke baad **Redeploy** karna hota hai.

## Admin login (pehli baar)

1. `https://<your-site>/admin` kholo → email + password daalo → **First time? Create account**.
2. Email mein aaya confirmation link kholo (link localhost par jaaye to bhi account confirm ho jaata hai).
3. Wapas `/admin` par login karo → **one-time owner code** daalo (Claude se mila hai). Aap owner ban jaoge; code fir kaam nahi karega.
4. Team member add karne ke liye: woh khud account banaye, fir Supabase SQL editor mein:
   `select add_team_member('their@email.com','Name','manager');` (owner login se) — ya Claude ko bolo.

## Test

- `/api/health` kholo → `database: ok`, `server_secret: true` dikhna chahiye.
- Kisi page ka form bharo → `/admin` mein lead dikhegi.
- Razorpay **Test mode** keys se pehle ₹49 flow check karo, fir Live keys daalo.
