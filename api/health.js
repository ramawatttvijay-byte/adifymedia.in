// GET /api/health : shows which integrations are switched on (never shows values).
import { json, rpc, razorpayReady, SECRET } from './_lib.js';
export async function GET() {
  let database = 'ok';
  try { await rpc('lead_brief', { p_secret: SECRET || 'x', p_lead: '00000000-0000-0000-0000-000000000000' }); }
  catch (e) { database = /forbidden/.test(e.message) ? (SECRET ? 'secret_mismatch' : 'ok_no_secret') : 'error'; }
  const on = (...k) => k.every(x => !!process.env[x]);
  return json({ ok: true, database, server_secret: !!SECRET, razorpay: razorpayReady(), razorpay_webhook: on('RAZORPAY_WEBHOOK_SECRET'),
    alerts: { whatsapp: on('WA_TOKEN', 'WA_PHONE_ID', 'WA_TEAM_NUMBER'), email: on('RESEND_API_KEY', 'ALERT_EMAIL_TO'), telegram: on('TELEGRAM_BOT_TOKEN', 'TELEGRAM_CHAT_ID') } });
}
