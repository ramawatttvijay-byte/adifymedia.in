// POST /api/pay/order {booking_id} : creates a Razorpay order for the paid strategy call.
import { rpc, readBody, json, razorpayReady, SECRET, CALL_PRICE_PAISE } from '../_lib.js';

export async function POST(request) {
  if (!razorpayReady() || !SECRET) return json({ ok: false, error: 'payments_not_configured' }, 501);
  const { booking_id, name, phone, email } = await readBody(request);
  if (!/^[0-9a-f-]{36}$/i.test(booking_id || '')) return json({ ok: false, error: 'bad_booking' }, 400);
  const { RAZORPAY_KEY_ID: id, RAZORPAY_KEY_SECRET: key } = process.env;
  const r = await fetch('https://api.razorpay.com/v1/orders', {
    method: 'POST',
    headers: { authorization: 'Basic ' + Buffer.from(`${id}:${key}`).toString('base64'), 'content-type': 'application/json' },
    body: JSON.stringify({ amount: CALL_PRICE_PAISE, currency: 'INR', receipt: `bk_${booking_id.slice(0, 30)}`, notes: { booking_id } }),
  });
  const order = await r.json().catch(() => ({}));
  if (!r.ok || !order.id) { console.error('razorpay order failed', r.status, order?.error?.description); return json({ ok: false, error: 'order_failed' }, 502); }
  try { await rpc('record_order', { p_secret: SECRET, p_booking: booking_id, p_order: order.id, p_amount: order.amount }); }
  catch (e) { console.error('record_order failed', e.message); return json({ ok: false, error: 'unknown_booking' }, 400); }
  return json({ ok: true, key_id: id, order_id: order.id, amount: order.amount, currency: order.currency,
    prefill: { name: name || '', contact: phone || '', email: email || '' } });
}
