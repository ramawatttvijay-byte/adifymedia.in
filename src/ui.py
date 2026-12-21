from common import *
# Shared v5 building blocks: label pills, gradient headings, CSS/SVG mockups

def lab(word): return f'<span class="lab">{word} <i>•</i> {word} <i>•</i> {word}</span>'
def scrib(t): return f'<span class="scrib" aria-hidden="true">{t}<svg viewBox="0 0 40 20"><path d="M4 4c8 6 14 9 18 12M22 16l2-9M22 16l-8 0"/></svg></span>'
def ul(word): # hand-drawn underline that draws in on reveal
    return f'<span class="ul">{word}<svg viewBox="0 0 300 24" preserveAspectRatio="none" aria-hidden="true"><path d="M4 16C60 8 150 4 296 10"/></svg></span>'

def frame(inner, cls=''): return f'<div class="mock {cls}"><div class="mi">{inner}</div></div>'

def m_ads():
    return frame('''<div class="m-chart"><div class="mc-h"><span>Leads from Meta Ads</span><em>Last 30 days</em></div>
<svg viewBox="0 0 320 150" class="draw"><defs><linearGradient id="gA" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3A63F3" stop-opacity=".28"/><stop offset="1" stop-color="#3A63F3" stop-opacity="0"/></linearGradient></defs>
<path class="area" d="M0 130 C30 120 45 96 70 100 S110 70 135 78 S175 40 200 52 S245 20 270 28 S305 12 320 8 V150 H0Z" fill="url(#gA)"/>
<path class="ln" d="M0 130 C30 120 45 96 70 100 S110 70 135 78 S175 40 200 52 S245 20 270 28 S305 12 320 8" fill="none" stroke="#3A63F3" stroke-width="3.2" stroke-linecap="round"/></svg>
<div class="mc-f"><div><i style="background:#3A63F3"></i><b data-to="1284">1,284</b><span>Leads</span></div><div><i style="background:#FF6A3D"></i><b>₹58</b><span>Cost per lead</span></div><div><i style="background:#22B35E"></i><b>4.1×</b><span>ROAS</span></div></div></div>''')

def m_social():
    cells=''.join(f'<i class="c{k}"></i>' for k in range(9))
    return frame(f'''<div class="m-ig"><div class="ig-h"><span class="pp">UT</span><span><b>urbantadka.jaipur</b><small>Restaurant · 18.4K followers</small></span><em>Follow</em></div>
<div class="ig-st"><span><b>412</b>posts</span><span><b data-to="18400">18.4K</b>followers</span><span><b>+218%</b>reach</span></div><div class="ig-g">{cells}</div>
<div class="ig-n"><span>♥</span><b>2,481 people</b> liked your reel</div></div>''')

def m_video():
    return frame('''<div class="m-reel"><div class="ph"><div class="rs"><span class="rt">3 mistakes that kill your skin glow</span><span class="play"></span><div class="rb"><i></i></div><div class="rc"><span>♥ 12.4K</span><span>💬 318</span><span>↗ 1.1K</span></div></div></div>
<div class="tl"><span>Hook</span><span>Story</span><span>Offer</span><span>CTA</span></div></div>''')

def m_web():
    return frame('''<div class="m-web"><div class="bw"><i></i><i></i><i></i><span>adifymedia.in</span></div><div class="bb"><div class="bh"><b></b><b></b><em>Book now</em></div><div class="bt"><i style="width:78%"></i><i style="width:56%"></i></div><div class="bbt"><span></span><span class="g"></span></div><div class="bc"><i></i><i></i><i></i></div></div>
<div class="score"><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.5"/><circle class="arc" cx="18" cy="18" r="15.5"/></svg><b>98</b><span>Speed score</span></div></div>''')

def m_leads():
    steps=[('meta','Instagram ad','4,820 clicks'),('web','Landing page','612 leads'),('chat','WhatsApp auto-reply','in 60 sec'),('target','CRM + follow-up','74 customers')]
    nodes=''.join(f'<div class="fn"><span class="fi">{ic(i,18)}</span><span><b>{a}</b><small>{b}</small></span></div>' for i,a,b in steps)
    return frame(f'<div class="m-flow">{nodes}<i class="pulse"></i></div>')

def m_google():
    return frame('''<div class="m-g"><div class="gs"><span class="gi"></span><span class="typed" data-type="skin clinic near me">skin clinic near me</span></div>
<div class="gr"><small>Sponsored</small><b>Glow Skin Clinic · Book a consultation today</b><p>Dermatologist-led treatments. Same-day slots in Udaipur.</p><div class="gl"><span>Call now</span><span>Directions</span><span>Book online</span></div></div>
<div class="gr dim"><b></b><p></p></div><div class="gk"><span>CTR <b>11.2%</b></span><span>Cost per call <b>₹68</b></span></div></div>''')

MOCK={'meta-ads':m_ads,'social-media':m_social,'video-editing':m_video,'website-development':m_web,'lead-generation':m_leads,'google-ads':m_google}
