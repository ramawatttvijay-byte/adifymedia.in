// Shared helpers for the Vercel API functions (no npm dependencies).
import crypto from 'node:crypto';

// Public values (safe to ship). Override with env vars if the project moves.
const SB_URL = process.env.SUPABASE_URL || 'https://eiroyndegjppxjcfgdeu.supabase.co';
const SB_KEY = process.env.SUPABASE_ANON_KEY || 'sb_publishable_qhJHCv1NkipkNFn097qadw_GhCTkfXA';
export const SECRET = process.env.ADIFY_SERVER_SECRET || '';
export const CALL_PRICE_PAISE = Number(process.env.CALL_PRICE_PAISE || 4900);

export const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });

// Call a Postgres function exposed through Supabase PostgREST.
export async function rpc(fn, args) {
  const r = await fetch(`${SB_URL}/rest/v1/rpc/${fn}`, {
    method: 'POST',
    headers: { apikey: SB_KEY, 'content-type': 'application/json' },
    body: JSON.stringify(args),
  });
  const text = await r.text();
  let body; try { body = text ? JSON.parse(text) : null; } catch { body = text; }
  if (!r.ok) { const e = new Error((body && body.message) || `rpc ${fn} ${r.status}`); e.status = r.status; e.body = body; throw e; }
  return body;
}

// Read a request body sent as JSON or as a normal form post.
export async function readBody(request) {
  const type = request.headers.get('content-type') || '';
  const raw = await request.text();
  if (type.includes('application/json')) { try { return JSON.parse(raw || '{}'); } catch { return {}; } }
  return Object.fromEntries(new URLSearchParams(raw));
}

export const hmac = (secret, data) => crypto.createHmac('sha256', secret).update(data).digest('hex');
export function safeEqual(a, b) {
  const x = Buffer.from(String(a || '')), y = Buffer.from(String(b || ''));
  return x.length === y.length && crypto.timingSafeEqual(x, y);
}

export const razorpayReady = () => !!(process.env.RAZORPAY_KEY_ID && process.env.RAZORPAY_KEY_SECRET);

// ---- Team alerts. Each channel runs only if its env vars are set; failures never break the request.
async function whatsappAlert(text, vars) {
  const { WA_TOKEN, WA_PHONE_ID, WA_TEAM_NUMBER, WA_TEMPLATE, WA_TEMPLATE_LANG } = process.env;
  if (!WA_TOKEN || !WA_PHONE_ID || !WA_TEAM_NUMBER) return 'skipped';
  // A template message works any time; plain text only inside a 24h chat window.
  const msg = WA_TEMPLATE
    ? { type: 'template', template: { name: WA_TEMPLATE, language: { code: WA_TEMPLATE_LANG || 'en' },
        components: [{ type: 'body', parameters: vars.map(v => ({ type: 'text', text: String(v || '-').slice(0, 200) })) }] } }
    : { type: 'text', text: { body: text.slice(0, 4000) } };
  const results = await Promise.all(WA_TEAM_NUMBER.split(',').map(to => fetch(`https://graph.facebook.com/v21.0/${WA_PHONE_ID}/messages`, {
    method: 'POST', headers: { authorization: `Bearer ${WA_TOKEN}`, 'content-type': 'application/json' },
    body: JSON.stringify({ messaging_product: 'whatsapp', to: to.trim(), ...msg }),
  }).then(r => r.ok)));
  return results.every(Boolean) ? 'sent' : 'failed';
}
async function emailAlert(subject, text) {
  const { RESEND_API_KEY, ALERT_EMAIL_TO, ALERT_EMAIL_FROM } = process.env;
  if (!RESEND_API_KEY || !ALERT_EMAIL_TO) return 'skipped';
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST', headers: { authorization: `Bearer ${RESEND_API_KEY}`, 'content-type': 'application/json' },
    body: JSON.stringify({ from: ALERT_EMAIL_FROM || 'Adify Leads <onboarding@resend.dev>', to: ALERT_EMAIL_TO.split(','), subject, text }),
  });
  return r.ok ? 'sent' : 'failed';
}
async function telegramAlert(text) {
  const { TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID } = process.env;
  if (!TELEGRAM_BOT_TOKEN || !TELEGRAM_CHAT_ID) return 'skipped';
  const r = await fetch(`https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage`, {
    method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ chat_id: TELEGRAM_CHAT_ID, text: text.slice(0, 4000), disable_web_page_preview: true }),
  });
  return r.ok ? 'sent' : 'failed';
}
export async function notify(subject, text, vars = []) {
  const wrap = p => p.catch(e => { console.error('alert failed', e.message); return 'failed'; });
  const [whatsapp, email, telegram] = await Promise.all([wrap(whatsappAlert(text, vars)), wrap(emailAlert(subject, text)), wrap(telegramAlert(text))]);
  return { whatsapp, email, telegram };
}

export function leadText(l, title) {
  const rows = [
    title, '',
    `Name: ${l.name || '-'}`, `Phone: +${l.phone || '-'}`, l.email && `Email: ${l.email}`,
    l.business && `Business: ${l.business}`, l.city && `City: ${l.city}`, l.service && `Service: ${l.service}`,
    l.budget && `Budget: ${l.budget}`, l.message && `Message: ${l.message}`,
    `Form: ${l.form || '-'}  Page: ${l.page || '-'}`,
    (l.utm_source || l.utm_campaign) && `Source: ${[l.utm_source, l.utm_medium, l.utm_campaign].filter(Boolean).join(' / ')}`,
    l.phone && `WhatsApp: https://wa.me/${l.phone}`,
  ];
  return rows.filter(v => v !== undefined && v !== null && v !== false).join('\n');
}
