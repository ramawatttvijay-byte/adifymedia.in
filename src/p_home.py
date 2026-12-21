from common import *
from ui import *
DETAIL={
'meta-ads':(['Audience research and competitor ad analysis','Campaign setup with Pixel and Conversions API','4 to 12 fresh ad creatives every month','Daily optimisation and weekly report'],[('₹42','avg. cost per lead'),('3.8×','avg. return on ad spend')]),
'social-media':(['Monthly content calendar planned around your goals','12 to 30 branded posts, carousels and stories','Captions, hashtags and best-time scheduling','Comment and DM replies within working hours'],[('+218%','avg. reach in 90 days'),('4.6%','avg. engagement rate')]),
'video-editing':(['Hook-first editing for reels and shorts','Captions, sound design, transitions and colour','Ad-ready versions in 9:16, 1:1 and 16:9','48-hour delivery with 2 revision rounds'],[('62%','avg. watch-through rate'),('48 hrs','standard delivery')]),
'website-development':(['Mobile-first design that loads under 2 seconds','WhatsApp, call and lead forms on every page','SEO setup, Google Analytics and Meta Pixel','Domain, hosting and SSL handled for you'],[('1.4s','avg. load time'),('2.7×','more enquiries vs. old sites')]),
'lead-generation':(['High-converting landing page for one offer','Meta and Google ads driving qualified traffic','Leads delivered to CRM and Google Sheet instantly','Automatic WhatsApp reply within 60 seconds'],[('60 sec','first response to every lead'),('-48%','avg. drop in cost per lead')]),
'google-ads':(['Keyword research with buying intent','Search, Performance Max and local campaigns','Call and form conversion tracking','Negative keywords to stop wasted spend'],[('11.2%','avg. click-through rate'),('₹68','avg. cost per call')]),
}
BRANDS=[('Shree Builders',"font:700 24px 'Inter Tight';letter-spacing:-.04em"),('GLOW SKIN',"font:500 18px Inter;letter-spacing:.32em"),('Aarambh',"font:italic 30px 'Instrument Serif'"),('urban tadka',"font:700 24px Inter;letter-spacing:-.05em;text-transform:lowercase"),('FITZONE',"font:800 22px 'Inter Tight';font-style:italic;letter-spacing:.02em"),('Kesari',"font:italic 32px 'Instrument Serif'"),('nest/interiors',"font:500 22px 'Inter Tight';letter-spacing:-.02em"),('VEDACARE',"font:600 17px Inter;letter-spacing:.24em")]
def marquee(): return ''.join(f'<span style="{st}">{b}</span>' for b,st in BRANDS*2)
FEAT=[
('meta-ads','ADS','Meta Ads that bring enquiries daily','We find the people most likely to buy, show them one clear offer, and send every lead straight to your WhatsApp. No boosting posts and hoping.',['Facebook Ads','Instagram Ads','Lead forms','Retargeting'],8000,'/month'),
('google-ads','SEARCH','Show up the moment they search','Search, Maps and Performance Max campaigns that target buying intent, with every call and form tracked to the keyword.',['Search Ads','Google Maps','Performance Max'],8000,'/month'),
('social-media','SOCIAL','A feed that builds trust before the call','Content calendar, design, captions, posting and replies handled every week, so your page looks as good as your business.',['Instagram','Facebook','Content calendar','Community'],7000,'/month'),
('video-editing','REELS','Reels edited to stop the scroll','Send raw clips from your phone. Get back hook-first reels and ad videos with captions, music and motion graphics in 48 hours.',['Reels','Ad videos','Captions','Motion graphics'],5000,' for 8 reels'),
('website-development','WEB','Websites that turn visitors into calls','Fast, mobile-first websites and landing pages with WhatsApp, call buttons, lead forms and tracking built in from day one.',['Websites','Landing pages','SEO setup','Tracking'],12000,' one time'),
('lead-generation','AUTOMATE','Every lead captured, answered, tracked','Ads, landing page, CRM and instant WhatsApp follow-up working as one system, so no enquiry is ever missed or left waiting.',['CRM','WhatsApp automation','Lead alerts','Reports'],12000,'/month'),
]
CASES=[
('-77%','Cost per lead cut in 60 days','Shree Builders filled site visits from their own ads instead of buying portal leads','Real estate · Jaipur','SB','c1','"We used to buy leads from portals. Now site visits come from our own ads every week."','Sanjay B., Director'),
('3.3×','More bookings in 90 days','Glow Skin Clinic went from empty weekdays to a fully booked appointment calendar','Healthcare · Udaipur','GS','c2','"Our calendar is full for the first time. The weekly report is so easy to read."','Dr. Neha G., Founder'),
('4.5×','More admission enquiries','Aarambh Academy turned one landing page and WhatsApp follow-up into a full batch','Education · Kota','AA','c3','"The WhatsApp auto-reply alone doubled how many parents we actually spoke to."','Rakesh A., Owner'),
('₹18L','Festive season revenue','Kesari Jewellers planned reels and ads two months ahead and had their best Diwali ever','Retail · Jodhpur','KJ','c4','"Festive sales were our best ever. They planned everything two months ahead."','Mohit K., Owner'),
('140','Trial sign-ups in one month','FitZone Gym launched a new branch with a ₹999 trial offer and a full first month','Fitness · Ajmer','FZ','c5','"140 trial sign-ups in the first month of our new branch. Unreal."','Arjun S., Partner'),
]
FQ=[dict(q='How soon will I see results?',a='Most clients get their first leads within 3 to 7 days of launch. Costs usually settle and improve over the first 30 to 45 days as campaigns learn.'),
    dict(q='Is ad spend included in your fee?',a='No. Ad spend goes directly from your account to Meta or Google, so you keep full control and see every rupee. Our fee covers strategy, creatives, management and reporting.'),
    dict(q='Why is the strategy call ₹49?',a="It keeps the calendar for serious business owners, so every call gets a senior strategist and real preparation. The ₹49 is adjusted in your first invoice and fully refunded if we can't take the call. WhatsApp questions are always free."),
    dict(q='Do I need to sign a long contract?',a='No. Plans are month to month after the first month. We keep clients by results, not lock-ins.'),
    dict(q='Who owns the ad accounts and pages?',a='You do. Every ad account, page, pixel and website is set up in your business name and you get full admin access.')]
TST=[('KJ','Mohit K.','Kesari Jewellers, Jodhpur','Festive season sales were our best ever. Adify planned the reels and ads two months ahead.'),('UT','Pooja R.','Urban Tadka, Jaipur','Our Instagram finally looks like a brand. Weekend footfall went up noticeably.'),('FZ','Arjun S.','FitZone Gym, Ajmer','140 trial sign-ups in the first month of our new branch. The landing page converted brilliantly.'),('GS','Dr. Neha G.','Glow Skin Clinic, Udaipur','Our appointment calendar is full for the first time. The weekly report is so easy to read.'),('SB','Sanjay B.','Shree Builders, Jaipur','We stopped buying portal leads. Site visits now come from our own ads every week.'),('AA','Rakesh A.','Aarambh Academy, Kota','The WhatsApp auto-reply alone doubled how many parents we actually spoke to.')]

def feat_block(k,i,l,h,d,cs,p,u,extra=''):
    chips=''.join(f'<span>{c}</span>' for c in cs)
    return f'<div class="feat {"flip" if k%2 else ""}"><div class="ft">{lab(l)}<h2 class="gt rv-split">{h}</h2><p class="lead">{d}</p>{extra}<div class="chips">{chips}</div><div class="fp"><span>From <b>₹{p:,}</b>{u}</span><a class="lnk" href="services.html#{i}">How it works</a></div></div><div class="fv rv-zoom">{MOCK[i]()}</div></div>'

def case_vis(c,k,m=False):
    pat='<span>Adify</span>'*24
    return f'<div class="cvis {c[5]} {"m" if m else ""} {"on" if k==0 and not m else ""}" data-i="{k}"><div class="pat" aria-hidden="true">{pat}</div><div class="cbig">{c[0]}</div><div class="cav">{c[4]}</div><p class="cind">{c[3]}</p></div>'

def cases_block(cases=CASES):
    cv=''.join(case_vis(c,k) for k,c in enumerate(cases))
    ct=''.join(f'<article class="citem" data-i="{k}">{case_vis(c,k,True)}<span class="cpill">{c[1]}</span><h3>{c[2]}</h3><p class="cq">{c[6]}<span>{c[7]} · {c[3]}</span></p></article>' for k,c in enumerate(cases))
    return f'<div class="cgrid"><div class="cstick">{cv}</div><div class="clist">{ct}</div></div>'

def tcards(): return ''.join(f'<figure class="tcard"><div class="stars" aria-label="5 out of 5">★★★★★</div><blockquote>"{t[3]}"</blockquote><figcaption><span class="av">{t[0]}</span><span><b>{t[1]}</b><small>{t[2]}</small></span></figcaption></figure>' for t in TST)
def logos(): return ''.join(f'<span class="lt" style="{st}">{b}</span>' for b,st in BRANDS)

def cmp_block():
    oth=['Slow replies, days to get an answer','Boosted posts with no clear offer','Reports full of reach and likes','Lock-in contracts','Accounts held in the agency\'s name']
    us=['WhatsApp reply within 30 minutes','One offer, one audience, one goal per campaign','Weekly report in leads, bookings and sales','Month to month after the first month','Every account in your business name']
    return '<div class="cmp"><div class="co rv-up"><span class="ctag">Usual agency</span><ul>'+''.join(f'<li>{t}</li>' for t in oth)+'</ul></div><div class="cu rv-up"><span class="ctag b">Adify Media</span><ul>'+''.join(f'<li>{t}</li>' for t in us)+'</ul></div></div>'

def proc_block():
    steps=[('Plan your growth','A 20-minute call and a free video audit of your page, ads, website and three competitors. You get one clear plan: budget, targets and expected leads.'),('We build and launch','Creatives, landing page, tracking and WhatsApp automation go live within 7 days. You approve everything before a rupee is spent.'),('Count the leads','A weekly report in plain numbers: leads, cost per lead, bookings and sales. We keep testing to bring the cost down every month.')]
    sp=''.join(f'<div class="pstep"><span class="pn">{k+1}</span><div><h3>{a}</h3><p class="mute">{b}</p></div></div>' for k,(a,b) in enumerate(steps))
    bars=''.join(f'<i style="--h:{h}%"><em>{v}</em></i>' for h,v in [(34,'W1'),(48,'W2'),(42,'W3'),(66,'W4'),(58,'W5'),(84,'W6'),(100,'W7')])
    return f'<div class="proc"><div class="psteps"><i class="pline"><i></i></i>{sp}</div><div class="pvis rv-zoom">{frame(f"<div class=m-bars><div class=mc-h><span>Weekly leads</span><em>after launch</em></div><div class=bars2>{bars}</div><div class=tip>Avg. cost per lead down <b>-41%</b></div></div>")}</div></div>'

def page():
    svc=''.join(f'<a class="si rv-up" href="services.html#{s["id"]}"><span class="sic">{ic(s["ic"])}</span><span><b>{s["n"]}</b><span>{s["s"]}</span></span></a>' for s in SERVICES)
    feats=''.join(f'<section class="sec fsec" id="f-{f[0]}"><div class="wrap">{feat_block(k,*f)}</div></section>' for k,f in enumerate(FEAT))
    plat=''.join(f'<span class="plat">{ic(i,18)}{n}</span>' for i,n in [('meta','Meta Ads'),('smm','Instagram'),('google','Google Ads'),('video','YouTube'),('chat','WhatsApp')])
    L=logos()
    return head('Adify Media | Performance marketing agency in India','Meta Ads, Google Ads, social media, reels, websites and lead generation for Indian businesses. Book a ₹49 strategy call or chat on WhatsApp.','index.html')+f'''
<section class="hero2" data-dot="Home"><div class="wrap">
<span class="live rv-up"><i></i>Only 5 new brands each month · December slots open</span>
<h1 class="gt rv-split">Turn your ad spend into more {ul("sales.")}</h1>
<p class="hstat rv-up"><span><b data-to="120" data-suf="+">120+</b> brands grown</span><i>|</i><span><b data-to="2.4" data-dec="1" data-pre="₹" data-suf=" Cr">₹2.4 Cr</b> ad spend</span><i>|</i><span><b data-to="4.1" data-dec="1" data-suf="×">4.1×</b> avg. ROAS</span></p>
<p class="lead rv-up">More <span class="rot" data-words="leads|bookings|admissions|orders|site visits">leads</span> for your business from Meta Ads, Google Ads, content and WhatsApp follow-up, run as one system and reported to the rupee every week.</p>
<div class="row hbtn rv-up"><a class="btn pri" href="book-call.html">Book strategy call · ₹49</a><a class="btn ghost" href="{START}">Share your requirement</a></div>
<p class="small mute rv-up">₹49 is adjusted in your first invoice. Full refund if we can't take your call.</p>
<div class="plats rv-up"><p>We plan and run campaigns on</p><div>{plat}</div></div>
<div class="sticker s1" aria-hidden="true"><b>+142</b><span>leads this week</span></div><div class="sticker s2" aria-hidden="true"><b>₹58</b><span>cost per lead</span></div><div class="sticker s3" aria-hidden="true"><span class="dot"></span><span>New lead on WhatsApp</span></div>
</div></section>

<section class="sec" id="services" data-dot="Services"><div class="wrap glowcard"><div class="glow" aria-hidden="true"></div><div class="head center">{scrib("All in one")}<h2 class="gt rv-split">Our Services</h2><p class="lead">Everything a business needs to grow from zero, handled by one team and measured in leads and sales.</p></div>
<div class="sgrid">{svc}</div><p class="ask rv-up">Not sure where to start? <a href="book-call.html">Let's plan it on a call</a></p></div></section>
{feats}
<section class="sec" id="work" data-dot="Clients"><div class="wrap clients"><div class="chead"><h2 class="rv-split">Our Clients</h2><div class="track" aria-hidden="true">{L}{L}</div></div>
{cases_block()}<p class="ask rv-up">Want results like these? <a href="book-call.html">Let's schedule a call</a></p></div></section>

<section class="sec" id="process" data-dot="Process"><div class="wrap"><div class="head center">{lab("ONBOARDING")}<h2 class="gt rv-split">How it starts</h2><p class="lead">From first call to first lead in 7 days.</p></div>{proc_block()}</div></section>

<section class="sec" id="why" data-dot="Why us"><div class="wrap"><div class="head center">{lab("DIFFERENT")}<h2 class="gt rv-split">What makes us different?</h2><p class="lead">Adify Media vs. the usual agency</p></div>{cmp_block()}<p class="ask rv-up">Still have a question? <a href="{START}">Share your requirement</a></p></div></section>

<section class="sec" id="reviews" data-dot="Reviews"><div class="wrap"><div class="head center">{lab("REVIEWS")}<h2 class="gt rv-split">Hear from them</h2><p class="lead"><span class="stars">★★★★★</span> 4.9 from 120+ Google reviews</p></div>
<div class="tmarq"><div class="tt">{tcards()}{tcards()}</div></div>
<div class="lwall"><div class="lrow">{L}{L}</div><div class="lrow r">{L}{L}</div></div></div></section>

<section class="sec" id="faq" data-dot="FAQ"><div class="wrap narrow"><div class="head center"><h2 class="gt rv-split">Need help?</h2></div><div class="faqs">{faq(FQ)}</div><p class="ask rv-up"><a href="faq.html">See all questions</a></p></div></section>
{CTA}'''+foot()
