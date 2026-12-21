from common import *
def book():
    days=['Today','Tomorrow','This week']
    slots=['11 AM','1 PM','3 PM','5 PM','7 PM','Any time']
    gets=[('target','A clear growth diagnosis','Why your current marketing is or isn\'t bringing customers.'),('chart','Budget and lead forecast','What your budget can realistically bring, and what each lead should cost.'),('bolt','3 actions for this month','Specific changes you can start with us or on your own.'),('user','Talk to a senior strategist','Not a sales executive. The person who would plan your campaigns.')]
    fq=[dict(q='Why do you charge ₹49 for the call?',a='So that we can give real time and attention to business owners who are serious about growing. It is adjusted in your first invoice if you work with us.'),dict(q='What if I miss the call or my slot is not available?',a='We will reschedule once at no cost. If we cannot find a time that works, you get a full refund within 5 to 7 working days.'),dict(q='Can I just chat on WhatsApp instead?',a='Yes. WhatsApp chat is always free for questions about services and pricing. The call is for a personalised plan.'),dict(q='How is the call done?',a='On Google Meet or a normal phone call, whichever you prefer. It lasts about 20 minutes.')]
    return head('Book a strategy call | Adify Media','Book a 20-minute performance marketing strategy call with Adify Media for ₹49, adjusted in your first invoice.','book-call.html')+f'''
<section class="phero"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / Book a call</p><h1>Get a growth plan in <em>20 minutes</em>.</h1><p class="lead">Book a one-on-one strategy call with a senior performance marketer. ₹49 to book, adjusted in your first invoice.</p></div></section>
<section class="sec" style="padding-top:clamp(40px,5vw,72px)"><div class="wrap bk">
<div style="display:grid;gap:28px"><div class="ticket"><div class="row" style="justify-content:space-between"><span class="tag" style="color:#C9CCD8">Strategy call</span><span class="small" style="color:#A3A7B7">20 min · Google Meet or phone</span></div><div class="amt">₹49</div><p style="color:#C9CCD8">Adjusted in your first invoice · Full refund if we can't take your call</p></div>
<div style="display:grid;gap:18px">{"".join(f'<div class="row" style="gap:16px;align-items:flex-start;flex-wrap:nowrap"><span class="ico">{ic(i)}</span><div><b style="font-weight:600">{t}</b><p class="mute small" style="margin-top:2px">{d}</p></div></div>' for i,t,d in gets)}</div>
<div class="card" style="display:grid;gap:12px"><b style="font:600 20px var(--fd)">Just have a quick question?</b><p class="mute">WhatsApp chat is free. Ask about services, pricing or timelines.</p><a class="btn wa" href="{WA}" style="justify-self:start">Chat on WhatsApp</a></div></div>
<form class="fcard" id="bookForm" name="book-call" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-pay="{PAY49}" data-wa="{PHONE_RAW}" novalidate><input type="hidden" name="form-name" value="book-call"><p hidden><label>Leave empty<input name="bot-field"></label></p>
<div id="bkWrap" style="display:grid;gap:18px"><b style="font:600 24px var(--fd);letter-spacing:-.02em">Book your call</b>
<label class="f">Your name<input name="name" required placeholder="Full name" autocomplete="name"></label>
<label class="f">WhatsApp number<input name="phone" type="tel" inputmode="numeric" required placeholder="10-digit mobile" autocomplete="tel"></label>
<label class="f">Business name and city<input name="business" required placeholder="e.g. Glow Skin Clinic, Udaipur"></label>
<label class="f">What do you need help with?<select name="service">{SERVICE_OPTS}</select></label>
<label class="f">Monthly marketing budget<select name="budget"><option>Under ₹15,000</option><option>₹15,000 to ₹50,000</option><option>₹50,000 to ₹1 lakh</option><option>Above ₹1 lakh</option></select></label>
<div class="f"><span style="font-weight:600;font-size:15px">Preferred day</span><div class="slots">{"".join(f'<label><input type="radio" name="day" value="{d}" {"required" if k==0 else ""}>{d}</label>' for k,d in enumerate(days))}</div></div>
<div class="f"><span style="font-weight:600;font-size:15px">Preferred time</span><div class="slots">{"".join(f'<label><input type="radio" name="slot" value="{t}" {"required" if k==0 else ""}>{t}</label>' for k,t in enumerate(slots))}</div></div>
<label class="cons"><input type="checkbox" name="consent" required><span>I agree to be contacted on WhatsApp and phone, and to the <a href="refund.html">refund policy</a>.</span></label>
<p class="err">Please fill every field, choose a day and time, and enter a valid 10-digit number.</p>
<button class="btn pri" type="submit" style="justify-content:space-between">Continue to pay ₹49</button>
<p class="small mute center">{ic("lock",14)} Secure payment by Razorpay · UPI, cards, net banking</p></div>
<div class="done" id="bkDone"><span class="ico" style="width:64px;height:64px;border-radius:50%;background:var(--blue)">{ic("shield",30)}</span><h3>Almost done! Complete your ₹49 payment.</h3><p class="mute">Your details are saved. Pay securely to confirm your slot, then we'll send the meeting link on WhatsApp.</p><a class="btn pri" id="bkPay" href="#" style="display:none">Pay ₹49 securely</a><a class="btn wa" id="bkWa" href="{WA}">Confirm on WhatsApp</a><p class="small mute">If the payment button is not visible, tap Confirm on WhatsApp and we'll send you the payment link.</p></div></form>
</div></section>
<section class="sec soft"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr));gap:56px;align-items:start"><div style="display:grid;gap:22px"><span class="tag">About the call</span><h2>Good to know</h2></div><div>{faq(fq)}</div></div></section>'''+foot()

def contact():
    return head('Contact | Adify Media','Contact Adify Media on WhatsApp, phone or email. Performance marketing agency in India.','contact.html')+f'''
<section class="phero"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / Contact</p><h1>Let's talk about <em>growth</em>.</h1><p class="lead">The fastest way to reach us is WhatsApp. We reply within 30 minutes, Monday to Saturday, 10 AM to 7 PM.</p></div></section>
<section class="sec" style="padding-top:clamp(40px,5vw,72px)"><div class="wrap bk"><div class="cinfo">
<a href="{WA}"><span class="ico" style="background:var(--wa)">{ic("chat")}</span><div style="display:block;padding:0;background:none"><b>WhatsApp</b><span>{PHONE} · free chat</span></div></a>
<a href="tel:+{PHONE_RAW}"><span class="ico">{ic("phone")}</span><div style="display:block;padding:0;background:none"><b>Call</b><span>{PHONE}</span></div></a>
<a href="mailto:{EMAIL}"><span class="ico">{ic("mail")}</span><div style="display:block;padding:0;background:none"><b>Email</b><span>{EMAIL}</span></div></a>
<div><span class="ico">{ic("pin")}</span><div style="display:block;padding:0;background:none"><b>Office</b><span>{CITY} · visits by appointment</span></div></div>
<div><span class="ico">{ic("clock")}</span><div style="display:block;padding:0;background:none"><b>Working hours</b><span>Monday to Saturday, 10 AM to 7 PM</span></div></div></div>
<form class="qform fcard" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field"><input type="hidden" name="form-name" value="contact"><p hidden><label>Leave empty<input name="bot-field"></label></p><b style="font:600 24px var(--fd);letter-spacing:-.02em">Send us a message</b><label class="f">Your name<input name="name" required autocomplete="name"></label><label class="f">WhatsApp number<input name="phone" type="tel" inputmode="numeric" required autocomplete="tel"></label><label class="f">Email (optional)<input name="email" type="email" autocomplete="email"></label><label class="f">Service<select name="service">{SERVICE_OPTS}</select></label><label class="f">Message<textarea name="message" rows="4" placeholder="Tell us about your business and goals"></textarea></label><button class="btn pri" type="submit" style="justify-content:space-between">Send message</button><p data-msg class="small" style="display:none"></p></form></div></section>'''+foot()

LEGAL={
'privacy':('Privacy policy','How Adify Media collects, uses and protects your personal data.',[
('What we collect','When you fill a form, book a call or message us, we collect your name, phone number, email, business details and anything you choose to share. When you visit the website we collect anonymous usage data through Google Analytics, Meta Pixel and Microsoft Clarity.'),
('How we use it','To reply to your enquiry, schedule calls, prepare proposals, deliver services, send invoices and improve our website and ads. We do not sell or rent your personal data to anyone.'),
('Payments','Payments are processed by Razorpay. We never see or store your card, UPI PIN or bank login details.'),
('Sharing','We share data only with service providers that help us run the business (hosting, payments, email, WhatsApp, analytics), and only as needed. We may disclose data if required by law.'),
('Your rights','Under India\'s Digital Personal Data Protection Act, 2023, you can ask us to access, correct or delete your data, or withdraw consent, by writing to '+EMAIL+'. We respond within 30 days.'),
('Cookies','We use cookies for analytics and advertising measurement. You can block cookies in your browser settings.'),
('Contact','Questions about privacy: '+EMAIL+' · '+PHONE+'.')]),
'terms':('Terms of service','The terms that apply when you use this website or buy services from Adify Media.',[
('Services','Adify Media provides digital marketing services including ads management, social media management, video editing, website development and lead generation. The exact scope, deliverables and timelines are confirmed in writing before work starts.'),
('Fees and ad spend','Management fees are as per the plan or proposal you accept and are exclusive of 18% GST. Advertising spend is paid by you directly to Meta, Google or other platforms and is not part of our fee.'),
('Payments','Monthly plans are billed in advance. One-time projects are billed 50% to start and 50% on delivery unless agreed otherwise. Late payments may pause work.'),
('Results','We work to agreed targets and best practices, but ad results depend on platforms, markets and your offer. Except where a written results promise is agreed, we do not guarantee specific sales or revenue.'),
('Ownership','You own your ad accounts, pages, content created for you and your website once fees are paid in full. We may show non-confidential work in our portfolio unless you ask us not to.'),
('Cancellation','Monthly plans can be cancelled with 15 days written notice before the next billing date. See the refund and cancellation policy for details.'),
('Governing law','These terms are governed by the laws of India. Disputes are subject to the courts of '+CITY.split(",")[0]+'.')]),
'refund':('Refund and cancellation policy','When and how refunds work for Adify Media services and strategy calls.',[
('Strategy call (₹49)','If we cannot take your booked call and you do not wish to reschedule, you get a full refund. If you miss the call, we reschedule once at no cost. The ₹49 is adjusted in your first invoice if you start a paid service within 7 days.'),
('Monthly plans','You can cancel with 15 days notice before the next billing date. Fees for the current month are not refundable once work has started, as strategy, creatives and campaign setup begin immediately.'),
('One-time projects','The 50% advance is refundable in full if you cancel before work begins. After work begins, the advance covers work completed and is not refundable.'),
('Ad spend','Ad spend is paid directly to Meta or Google from your account and is governed by their policies. We cannot refund platform charges.'),
('How refunds are paid','Approved refunds are processed to the original payment method within 5 to 7 working days through Razorpay.'),
('Contact','For any refund request write to '+EMAIL+' or WhatsApp '+PHONE+'.')]),
'delivery':('Service delivery policy','How and when Adify Media delivers its digital services.',[
('Digital services only','All Adify Media services are delivered digitally. No physical goods are shipped.'),
('Strategy calls','Calls are delivered on Google Meet or phone at the confirmed slot. The meeting link is sent on WhatsApp and email after payment.'),
('Monthly services','Onboarding starts within 24 hours of payment. Campaigns typically go live within 7 working days after we receive access and materials from you.'),
('Projects','Websites are delivered in 10 to 21 working days depending on scope. Reels are delivered within 48 hours of receiving raw footage, with two revision rounds.'),
('Reports','Performance reports are shared weekly on WhatsApp and through a live dashboard link.')])}
def legal(k):
    t,d,secs=LEGAL[k]
    return head(f'{t} | Adify Media',d,f'{k}.html')+f'''<section class="phero"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / {t}</p><h1 style="font-size:clamp(40px,5vw,72px)">{t}</h1><p class="lead">Last updated 19 December 2026.</p></div></section><section class="sec" style="padding-top:56px"><div class="wrap page-legal">{"".join(f"<h2>{h}</h2><p>{p}</p>" for h,p in secs)}</div></section>'''+foot()

def notfound():
    return head('Page not found | Adify Media','This page does not exist.','')+f'''<section class="phero"><div class="wrap"><p class="crumb">Error 404</p><h1>This page took a wrong turn.</h1><p class="lead">The link may be old or mistyped. Let's get you back to growing your business.</p><div class="row" style="margin-top:20px"><a class="btn pri" href="index.html">Go to homepage</a><a class="btn wa" href="{WA}">Chat on WhatsApp</a></div></div></section>'''+foot()
