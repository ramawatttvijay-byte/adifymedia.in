import urllib.parse, os
# ---- one place for real business details (replace before indexing) ----
PAY49="https://rzp.io/rzp/SqlQ2x3"  # Razorpay Payment Page link for the ₹49 call, e.g. https://rzp.io/rzp/xxxx
PHONE="+91 98765 43210"; PHONE_RAW="919876543210"; EMAIL="hello@adifymedia.in"; CITY="Jaipur, Rajasthan"
NOINDEX=os.environ.get("ADIFY_INDEX")!="1"
_LM=os.environ.get("ADIFY_LEADS") or ("api" if os.environ.get("VERCEL")=="1" else "")
LEADS_ATTR=f' data-leads="{_LM}"' if _LM in ("wa","api") else ""
def wa(text="Hi Adify Media, I want to grow my business. Can we talk?"): return f"https://wa.me/{PHONE_RAW}?text="+urllib.parse.quote(text)
WA=wa()
START='start.html'
I={ # stroke icons (24 viewBox)
'meta':'<path d="M3 11l18-7-7 18-2-8-9-3z"/>',
'smm':'<rect x="3" y="3" width="18" height="18" rx="4"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".5"/>',
'video':'<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/>',
'web':'<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
'lead':'<path d="M3 4h18l-7 9v6l-4 2v-8z"/>',
'google':'<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/>',
'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
'chev':'<path d="M6 9l6 6 6-6"/>',
'menu':'<path d="M4 7h16M4 12h16M4 17h16"/>',
'shield':'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
'chart':'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>',
'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
'lock':'<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/>',
'chat':'<path d="M21 12a8 8 0 01-11.6 7.1L3 21l1.9-6.4A8 8 0 1121 12z"/>',
'phone':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>',
'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
'pin':'<path d="M12 21s-7-6-7-12a7 7 0 0114 0c0 6-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
'star':'<path d="M12 3l2.8 5.9 6.2.9-4.5 4.4 1 6.3L12 17.6 6.5 20.5l1-6.3L3 9.8l6.2-.9z"/>',
'target':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
'heart':'<path d="M12 20s-8-5-8-11a4.5 4.5 0 018-2.8A4.5 4.5 0 0120 9c0 6-8 11-8 11z"/>',
'bolt':'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
'eye':'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
}
def ic(n,s=24,c="currentColor",w=2): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'
WAI='<svg viewBox="0 0 32 32" fill="#fff" aria-hidden="true"><path d="M16 3a13 13 0 00-11.2 19.6L3 29l6.6-1.7A13 13 0 1016 3zm0 23.6c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1116 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 01-4.3-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 00-.9.4 3.7 3.7 0 00-1.1 2.7 6.4 6.4 0 001.4 3.4 14.6 14.6 0 005.6 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 002.2-1.6 2.8 2.8 0 00.2-1.6c-.1-.1-.3-.2-.6-.3z"/></svg>'

SERVICES=[
dict(id='meta-ads',n='Meta Ads',ic='meta',s='Facebook & Instagram ads that bring leads daily',p=8000),
dict(id='social-media',n='Social Media Management',ic='smm',s='Content, posting and growth on autopilot',p=7000),
dict(id='video-editing',n='Video Editing & Reels',ic='video',s='Scroll-stopping reels and ad videos',p=5000),
dict(id='website-development',n='Website Development',ic='web',s='Fast websites that turn visitors into enquiries',p=12000),
dict(id='lead-generation',n='Lead Generation System',ic='lead',s='Ads + landing page + CRM + WhatsApp follow-up',p=12000),
dict(id='google-ads',n='Google Ads',ic='google',s='Be found when customers search for you',p=8000),
]
NAV=[('services.html','Services'),('pricing.html','Pricing'),('work.html','Our Work'),('about.html','About'),('faq.html','FAQ'),('contact.html','Contact')]

def logo(): return '<a class="logo" href="index.html" aria-label="Adify Media home"><b>Adify Media</b><i>DIGITAL GROWTH AGENCY</i></a>'

def head(title,desc,active,minimal=False):
    mega=''.join(f'<a href="services.html#{s["id"]}"><span class="ico">{ic(s["ic"])}</span><span><b>{s["n"]}</b><span>{s["s"]}</span></span></a>' for s in SERVICES)
    nav=''.join((f'<div class="dd"><button aria-haspopup="true" class="{"on" if active=="services.html" else ""}">Services {ic("chev",16)}</button><div class="mega">{mega}<a class="all" href="services.html">See all services and how they work</a></div></div>' if h=="services.html" else f'<a href="{h}" class="{"on" if h==active else ""}">{t}</a>') for h,t in NAV)
    mnav='<div class="ml">'+''.join(f'<a href="{h}" class="{"on" if h==active else ""}"><span>{t}</span>{ic("arrow",18)}</a>' for h,t in [('index.html','Home')]+NAV)+'</div>'+f'<div class="mcta"><a class="btn pri" href="book-call.html">Book strategy call · ₹49</a><a class="btn ghost" href="{START}">Share your requirement</a></div>'
    top=''
    hdr = f'''<header class="top"><div class="hbar">{logo()}<div class="hcta"><a class="btn pri sm" href="book-call.html">Book a call</a></div></div></header>''' if minimal else f'''<header class="top"><div class="hbar">{logo()}<nav class="main" aria-label="Main">{nav}</nav><div class="hcta"><a class="btn pri sm hb" href="book-call.html">Book a call</a><button class="burger" aria-label="Open menu" aria-expanded="false"><i></i><i></i></button></div></div><nav class="mnav" aria-label="Mobile">{mnav}</nav></header>'''
    return f'''<!DOCTYPE html>
<html lang="en" data-wa="{PHONE_RAW}"{LEADS_ATTR}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Adify Media agency website preview: a multi-page marketing site with home, services, pricing, case studies, about, FAQ and a free audit landing page. Clean white and deep navy design with a live ads dashboard, budget calculator and lead forms. Similar to a digital marketing agency website.">
<meta name="description" content="{desc}">{"<meta name=robots content=noindex>" if NOINDEX else ""}<meta name="theme-color" content="#F3F5FD"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 64 64%27%3E%3Crect width=%2764%27 height=%2764%27 rx=%2716%27 fill=%27%230A0B12%27/%3E%3Ctext x=%2732%27 y=%2744%27 font-family=%27Arial%27 font-weight=%27700%27 font-size=%2734%27 fill=%27%23fff%27 text-anchor=%27middle%27%3EA%3C/text%3E%3Ccircle cx=%2750%27 cy=%2744%27 r=%275%27 fill=%27%233A63F3%27/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Inter+Tight:wght@500;600;700&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css"></head><body>
<div class="aurora" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="grain" aria-hidden="true"></div>
{hdr}<main>'''

def foot():
    sv=''.join(f'<a href="services.html#{s["id"]}">{s["n"]}</a>' for s in SERVICES)
    soc=''.join(f'<a href="#" aria-label="{n}">{ic(i,18)}</a>' for n,i in [('Instagram','smm'),('Facebook','meta'),('YouTube','video'),('LinkedIn','user')])
    return f'''</main><footer><div class="wrap"><div class="fcard">
<div class="fhead">{logo()}<p>Performance marketing for Indian businesses. Ads, content, websites and WhatsApp follow-up, measured in leads and sales.</p><div class="row"><a class="btn pri sm" href="book-call.html">Book a call</a><a class="btn ghost sm" href="{START}">Get started</a></div></div>
<div class="fgrid">
<div><h4>Services</h4>{sv}</div>
<div><h4>Company</h4><a href="about.html">About us</a><a href="work.html">Our work</a><a href="pricing.html">Pricing</a><a href="faq.html">FAQ</a><a href="contact.html">Contact</a><a href="book-call.html">Book a call</a></div>
<div><h4>Policies</h4><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms of service</a><a href="refund.html">Refund and cancellation</a><a href="delivery.html">Service delivery</a></div>
<div><h4>Contact</h4><a href="{START}">Share your requirement</a><a href="mailto:{EMAIL}">{EMAIL}</a><p>Mon to Sat, 10 AM to 7 PM</p><p>{CITY}</p></div>
</div></div>
<div class="fbig" aria-hidden="true">Adify<span>.</span>Media</div>
<div class="fbot"><span>© 2026 Adify Media. All rights reserved.</span><div class="soc">{soc}</div></div>
<p class="demo">Preview build: phone number, address, client names and all results on this site are demo content for review.</p></div></footer>
<div class="mbar"><a href="{START}" class="mw" aria-label="Share your requirement">{ic("chat",20)}<span>Get started</span></a><a href="book-call.html" class="mc"><span>Book a call</span><b>₹49</b></a></div>
<script src="js/site.js"></script>
</body></html>'''

def faq(items,k=None):
    return ''.join(f'<details class="q" data-k="{k or q.get("k","")}"><summary>{q["q"]}</summary><p>{q["a"]}</p></details>' for q in items)

SERVICE_OPTS=''.join(f'<option>{s["n"]}</option>' for s in SERVICES)+'<option>Not sure yet</option>'
CTA=f'''<section class="sec"><div class="wrap"><div class="cta rv-up"><div><span class="tag" style="color:#C9CCD8">Two ways to start</span><h2 style="margin-top:22px">Ready for more customers this month?</h2><p style="margin-top:22px;font-size:19px;max-width:520px">Share your business details in 2 minutes and a strategist replies on WhatsApp, or book a 20-minute strategy call for ₹49, adjusted in your first invoice.</p>
<div class="row" style="margin-top:32px"><a class="btn pri" href="book-call.html">Book strategy call · ₹49</a><a class="btn ghost" href="{START}">Share your requirement</a></div></div>
<div class="qform startc"><b style="font:600 22px var(--fd);letter-spacing:-.02em">Start with your business details</b><p class="small mute">We work with a few brands at a time, so we ask a few questions first. It takes 2 minutes.</p><ul class="chk small"><li>About you and your business</li><li>Turnover and marketing budget</li><li>Your biggest problem and goal</li></ul><a class="btn pri" href="{START}">Fill the 2-minute form</a><p class="small mute">A strategist replies on WhatsApp within 30 minutes, Mon to Sat.</p></div></div></div></section>'''

# ---- Qualified-lead form: every enquiry fills this before WhatsApp opens ----
def _radios(name,vals,req=True):
    return '<div class="opts">'+''.join(f'<label><input type="radio" name="{name}" value="{v}" {"required" if (req and j==0) else ""}>{v}</label>' for j,v in enumerate(vals))+'</div>'
def bizform(name='qualify',title='Tell us about your business',submit='Submit my details'):
    inds=['Real estate','Clinic / healthcare','Coaching / education','Retail shop','Online store / D2C','Restaurant / cafe','Gym / fitness','Salon / beauty','Manufacturing / B2B','Services / consulting','Other']
    sv=''.join(f'<label><input type="checkbox" name="services" value="{s["n"]}" {"required" if k==0 else ""}>{s["n"]}</label>' for k,s in enumerate(SERVICES))
    return f'''<form class="fcard bizf" id="msForm" name="{name}" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate><input type="hidden" name="form-name" value="{name}"><p hidden><label>Leave empty<input name="bot-field"></label></p>
<div id="msWrap" style="display:grid;gap:20px"><div class="row" style="justify-content:space-between"><b style="font:600 22px var(--fd);letter-spacing:-.02em">{title}</b><span class="small mute" id="msCount">Step 1 of 4</span></div><div class="prog"><i></i></div>
<div class="fstep"><p class="stl">1 · About you</p>
<label class="f">Your full name<input name="name" required placeholder="e.g. Rahul Sharma" autocomplete="name"></label>
<label class="f">WhatsApp number<input name="phone" type="tel" inputmode="numeric" required placeholder="10-digit mobile number" autocomplete="tel"></label>
<label class="f">Email<input name="email" type="email" placeholder="you@business.com (optional)" autocomplete="email"></label>
<label class="f">City<input name="city" required placeholder="e.g. Jaipur" autocomplete="address-level2"></label>
<label class="f">Business address<textarea name="address" rows="2" required placeholder="Shop / office address with area"></textarea></label>
<p class="err">Please fill your name, a valid 10-digit WhatsApp number, city and address.</p><button type="button" class="btn pri" data-next>Continue</button></div>
<div class="fstep"><p class="stl">2 · Your business</p>
<label class="f">Business name<input name="business" required placeholder="e.g. Glow Skin Clinic"></label>
<label class="f">Industry<select name="industry" required><option value="">Choose your industry</option>{"".join(f"<option>{i}</option>" for i in inds)}</select></label>
<label class="f">What do you sell or do?<input name="sells" required placeholder="e.g. Skin and hair treatments for women"></label>
<span class="f">How old is the business?</span>{_radios("years",["Under 1 year","1 to 3 years","3 to 10 years","10+ years"])}
<label class="f">Website or Instagram link<input name="link" placeholder="instagram.com/yourbusiness (optional)"></label>
<p class="err">Please fill business name, industry, what you do and business age.</p><div class="row"><button type="button" class="btn ghost" data-back>Back</button><button type="button" class="btn pri" data-next style="flex:1">Continue</button></div></div>
<div class="fstep"><p class="stl">3 · Numbers</p>
<span class="f">Monthly turnover</span>{_radios("turnover",["Under ₹2 lakh","₹2 to 10 lakh","₹10 to 50 lakh","₹50 lakh to 1 crore","Above ₹1 crore"])}
<span class="f">Monthly marketing budget you can invest</span>{_radios("budget",["Under ₹15,000","₹15,000 to ₹50,000","₹50,000 to ₹1 lakh","Above ₹1 lakh"])}
<span class="f">Are you running ads right now?</span>{_radios("running_ads",["Yes, running now","Tried before, stopped","Never tried"])}
<p class="err">Please choose turnover, budget and ads status.</p><div class="row"><button type="button" class="btn ghost" data-back>Back</button><button type="button" class="btn pri" data-next style="flex:1">Continue</button></div></div>
<div class="fstep"><p class="stl">4 · Your problem and goal</p>
<span class="f">What do you need help with? (choose all that apply)</span><div class="opts chk2">{sv}</div>
<label class="f">Your biggest problem right now<textarea name="problem" rows="3" required minlength="20" placeholder="e.g. We get calls from ads but people don't convert, cost per lead is ₹400"></textarea></label>
<label class="f">What result do you want in the next 3 months?<input name="goal" required placeholder="e.g. 150 qualified leads a month"></label>
<span class="f">When do you want to start?</span>{_radios("start",["This week","This month","In 1 to 3 months","Just exploring"])}
<label class="cons"><input type="checkbox" name="consent" required><span>I agree to be contacted on WhatsApp and phone. My details stay private.</span></label>
<p class="err">Please choose a service, describe your problem (at least 20 letters), your goal, start time and tick consent.</p><div class="row"><button type="button" class="btn ghost" data-back>Back</button><button type="submit" class="btn pri" style="flex:1">{submit}</button></div></div>
<p class="small mute center">{ic("lock",14)} Takes 2 minutes. Your details are never shared.</p></div>
<div class="done" id="msDone"><span class="ico" style="width:64px;height:64px;border-radius:50%;background:#DCFCE7;color:var(--green)">{ic("shield",30)}</span><h3>Thank you. We have your details.</h3><p class="mute">A strategist reviews your business and replies on WhatsApp within 30 minutes (Mon to Sat, 10 AM to 7 PM). Tap below to open the chat with your details ready.</p><a class="btn wa" id="msWa" href="#">Continue on WhatsApp</a><a class="btn ghost" href="book-call.html">Or book a ₹49 strategy call</a></div></form>'''
