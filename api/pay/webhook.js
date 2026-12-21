// POST /api/pay/webhook : Razorpay server-to-server webhook (backup in case the browser closes before /verify).
// Razorpay dashboard -> Webhooks -> URL https://<site>/api/pay/webhook, events: payment.captured, order.paid
import { rpc, json, hmac, safeEqual, SECRET } from '../_lib.js';

export async function POST(request) {
  const secret = process.env.RAZORPAY_WEBHOOK_SECRET;
  if (!secret || !SECRET) return json({ ok: false, error: 'not_configured' }, 501);
  const raw = await request.text();
  if (!safeEqual(hmac(secret, raw), request.headers.get('x-razorpay-signature'))) return json({ ok: false, error: 'bad_signature' }, 400);
  const ev = JSON.parse(raw);
  const pay = ev?.payload?.payment?.entity;
  if (['payment.captured', 'order.paid'].includes(ev.event) && pay?.order_id) {
    await rpc('mark_paid', { p_secret: SECRET, p_order: pay.order_id, p_payment: pay.id, p_amount: pay.amount,
      p_raw: { event: ev.event, method: pay.method, email: pay.email, contact: pay.contact, status: pay.status } });
  }
  return json({ ok: true });
}
