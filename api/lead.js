// POST /api/lead : saves any website form as a lead in Supabase, then alerts the team.
import { rpc, readBody, json, notify, leadText, SECRET } from './_lib.js';

const FIELDS = ['name','phone','email','business','city','service','budget','message','form','page','day','slot','consent',
  'utm_source','utm_medium','utm_campaign','utm_content','utm_term','fbclid','gclid','referrer'];

export async function POST(request) {
  const b = await readBody(request);
  if (b['bot-field']) return json({ ok: true }); // honeypot: pretend success for bots
  for (const [a, k] of [['biz','business'],['bud','budget'],['services','service']]) if (b[a] && !b[k]) { b[k] = b[a]; delete b[a]; }
  const p = {};
  for (const k of FIELDS) if (b[k] !== undefined && b[k] !== '') p[k] = String(b[k]).slice(0, 2000);
  if (!p.form && b['form-name']) p.form = String(b['form-name']).slice(0, 60);
  // collect any extra fields (e.g. audit form answers) into message
  const extra = Object.entries(b).filter(([k, v]) => v && !FIELDS.includes(k) && !['form-name','bot-field'].includes(k));
  if (extra.length) p.message = [p.message, ...extra.map(([k, v]) => `${k}: ${String(v).slice(0, 300)}`)].filter(Boolean).join('\n');
  if (p.consent) p.consent = ['on','true','yes','1'].includes(String(p.consent).toLowerCase());
  p.user_agent = (request.headers.get('user-agent') || '').slice(0, 300);

  let res;
  try { res = await rpc('submit_lead', { p }); }
  catch (e) {
    const bad = /phone|name/i.test(e.message);
    console.error('submit_lead failed', e.message);
    return json({ ok: false, error: bad ? e.message : 'save_failed' }, bad ? 400 : 502);
  }

  if (!res.duplicate || res.booking_id) {
    let lead = { ...p, phone: (p.phone || '').replace(/\D/g, '').replace(/^0+/, '') };
    if (SECRET) { try { lead = (await rpc('lead_brief', { p_secret: SECRET, p_lead: res.lead_id })) || lead; } catch {} }
    const title = p.form === 'book-call' ? 'New ₹49 call booking (payment pending)' : 'New website lead';
    await notify(`${title}: ${lead.name || ''}`, leadText(lead, title), [lead.name, lead.phone, lead.service || lead.form, lead.page]);
  }
  return json({ ok: true, lead_id: res.lead_id, booking_id: res.booking_id || null, duplicate: !!res.duplicate });
}

export function GET() { return json({ ok: false, error: 'use POST' }, 405); }
