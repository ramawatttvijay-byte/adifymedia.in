// POST /api/pay/verify : browser sends Razorpay's success payload; we check the signature and mark the booking paid.
import { rpc, readBody, json, hmac, safeEqual, notify, leadText, SECRET, CALL_PRICE_PAISE } from '../_lib.js';

export async function POST(request) {
  const key = process.env.RAZORPAY_KEY_SECRET;
  if (!key || !SECRET) return json({ ok: false, error: 'payments_not_configured' }, 501);
  const { razorpay_order_id: o, razorpay_payment_id: p, razorpay_signature: s } = await readBody(request);
  if (!o || !p || !safeEqual(hmac(key, `${o}|${p}`), s)) return json({ ok: false, error: 'bad_signature' }, 400);
  const res = await rpc('mark_paid', { p_secret: SECRET, p_order: o, p_payment: p, p_amount: CALL_PRICE_PAISE, p_raw: { via: 'checkout', order_id: o, payment_id: p } });
  if (res?.lead_id) {
    const lead = await rpc('lead_brief', { p_secret: SECRET, p_lead: res.lead_id }).catch(() => null);
    if (lead) await notify(`₹49 paid: ${lead.name}`, leadText(lead, '✅ ₹49 call PAID - confirm the slot'), [lead.name, lead.phone, 'PAID call', lead.page]);
  }
  return json({ ok: true });
}
