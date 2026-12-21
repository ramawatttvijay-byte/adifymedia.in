{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const inr=n=>'₹'+Math.round(n).toLocaleString('en-IN');
document.documentElement.classList.add('js');

// mobile menu
const bg=$('.burger'),mn=$('.mnav');
if(bg&&mn)bg.addEventListener('click',()=>{const o=mn.classList.toggle('open');bg.setAttribute('aria-expanded',o)});

// reveal on scroll
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
$$('.rv-up').forEach(el=>io.observe(el));

// counters
const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,to=+el.dataset.to,dec=+(el.dataset.dec||0),pre=el.dataset.pre||'',suf=el.dataset.suf||'';
const fmt=v=>pre+(dec?v.toFixed(dec):Math.round(v).toLocaleString('en-IN'))+suf;
if(calm){el.textContent=fmt(to);return}let t0;const step=t=>{t0??=t;const p=Math.min((t-t0)/1400,1);el.textContent=fmt(to*(1-(1-p)**3));if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step)}),{threshold:.4});
$$('[data-to]').forEach(el=>co.observe(el));

// service tabs
$$('.tabs').forEach(tb=>{const bs=$$('.tbtn',tb),ps=$$('.tpanel',tb);bs.forEach((b,i)=>b.addEventListener('click',()=>{bs.forEach(x=>{x.classList.remove('on');x.setAttribute('aria-selected','false')});ps.forEach(x=>x.classList.remove('on'));b.classList.add('on');b.setAttribute('aria-selected','true');ps[i].classList.add('on')}))});

// carousels
$$('[data-car]').forEach(w=>{const c=$('.car',w);$$('[data-dir]',w).forEach(b=>b.addEventListener('click',()=>c.scrollBy({left:+b.dataset.dir*c.clientWidth*.8,behavior:calm?'auto':'smooth'})))});

// calculator
const cb=$('#cBudget');
if(cb){const ind={re:{cpl:220,conv:.04,val:400000},cl:{cpl:120,conv:.18,val:6000},co:{cpl:90,conv:.10,val:25000},ec:{cpl:60,conv:.06,val:1800},lo:{cpl:80,conv:.15,val:3000}};
const run=()=>{const b=+cb.value,i=ind[$('#cInd').value];$('#cBudgetOut').textContent=inr(b);const leads=b/i.cpl,cust=leads*i.conv;
$('#oLeads').textContent=Math.round(leads*.85).toLocaleString('en-IN')+'–'+Math.round(leads*1.15).toLocaleString('en-IN');$('#oCpl').textContent=inr(i.cpl*.85)+'–'+inr(i.cpl*1.15);$('#oCust').textContent=Math.max(1,Math.round(cust)).toLocaleString('en-IN');$('#oRev').textContent=inr(cust*i.val)};
cb.addEventListener('input',run);$('#cInd').addEventListener('change',run);run()}

// pricing toggle + category
const pr=$('#plans');
if(pr){let cyc='m',cat=pr.dataset.cat;const data=JSON.parse($('#planData').textContent);
const draw=()=>{const ps=data[cat];pr.innerHTML=ps.map(p=>{const v=cyc==='q'&&!p.unit?p.p*.9:p.p;return`<div class="card plan ${p.pop?'pop':''}">${p.pop?'<span class="badge">Most popular</span>':''}<div><h3>${p.n}</h3><p class="mute small" style="margin-top:6px">${p.f}</p></div><div class="price">${p.custom?'Custom':inr(v)}${p.custom?'':`<small> ${p.unit?(p.unit==='pack'?'per pack':p.unit):'/month'}</small>`}</div>${cyc==='q'&&!p.custom&&!p.unit?'<p class="small save">Save '+inr(p.p*.3)+' every quarter</p>':''}<ul class="chk">${p.i.map(x=>`<li>${x}</li>`).join('')}</ul><a class="btn ${p.pop?'pri':'blk'}" href="book-call.html">${p.custom?'Talk to us':'Get started'}</a></div>`}).join('')};
$$('[data-cyc]').forEach(b=>b.addEventListener('click',()=>{cyc=b.dataset.cyc;$$('[data-cyc]').forEach(x=>x.classList.toggle('on',x===b));draw()}));
$$('[data-cat]').forEach(b=>{if(b===pr)return;b.addEventListener('click',()=>{cat=b.dataset.cat;$$('button[data-cat]').forEach(x=>x.classList.toggle('on',x===b));draw()})});draw()}

// filters (work)
$$('.filters').forEach(f=>{const items=$$(f.dataset.items);$$('button',f).forEach(b=>b.addEventListener('click',()=>{$$('button',f).forEach(x=>x.classList.toggle('on',x===b));items.forEach(it=>it.style.display=(b.dataset.f==='all'||it.dataset.k===b.dataset.f)?'':'none')}))});

// faq search
const fs=$('#faqSearch');
if(fs){const qs=$$('details.q'),grp=$$('.fgrp');let cat='all';const apply=()=>{const t=fs.value.trim().toLowerCase();qs.forEach(q=>{const ok=(cat==='all'||q.dataset.k===cat)&&(!t||q.textContent.toLowerCase().includes(t));q.style.display=ok?'':'none';if(t&&ok)q.open=true});grp.forEach(g=>g.style.display=$$('details.q',g).some(q=>q.style.display!=='none')?'':'none');$('#faqNone').style.display=qs.some(q=>q.style.display!=='none')?'none':'block'};
fs.addEventListener('input',apply);$$('[data-fc]').forEach(b=>b.addEventListener('click',()=>{cat=b.dataset.fc;$$('[data-fc]').forEach(x=>x.classList.toggle('on',x===b));apply()}))}

// multi-step form
const ms=$('#msForm');
if(ms){const st=$$('.fstep',ms);let i=0;const show=n=>{i=n;st.forEach((s,k)=>s.classList.toggle('on',k===i));$('.prog i',ms).style.width=((i+1)/st.length*100)+'%';$('#msCount').textContent=`Step ${i+1} of ${st.length}`};
const ok=()=>{const s=st[i],e=$('.err',s);let good=$$('[required]',s).every(f=>(f.type==='radio'||f.type==='checkbox')?$$(`[name="${f.name}"]`,s).some(r=>r.checked):f.value.trim().length>=Math.max(1,f.minLength||0));const ph=$('input[type=tel]',s);if(good&&ph)good=/^[6-9]\d{9}$/.test(ph.value.replace(/\D/g,'').slice(-10));e.classList.toggle('on',!good);return good};
$$('[data-next]',ms).forEach(b=>b.addEventListener('click',()=>{if(ok())show(i+1)}));$$('[data-back]',ms).forEach(b=>b.addEventListener('click',()=>show(i-1)));
ms.addEventListener('submit',e=>{e.preventDefault();if(!ok())return;const d=formObj(ms),L={name:'Name',business:'Business',industry:'Industry',sells:'We do',city:'City',address:'Address',years:'Business age',link:'Link',turnover:'Monthly turnover',budget:'Marketing budget',running_ads:'Ads now',services:'Need help with',problem:'Biggest problem',goal:'3-month goal',start:'Start'};
const t=['Hi Adify Media, I filled the business form on your website.'];for(const k in L)if(d[k])t.push(L[k]+': '+d[k]);const w=$('#msWa');if(w)w.href='https://wa.me/'+document.documentElement.dataset.wa+'?text='+encodeURIComponent(t.join('\n'));
send(ms);$('#msWrap').style.display='none';$('#msDone').classList.add('on');ms.scrollIntoView({behavior:'smooth',block:'center'});ms.reset()});show(0)}

const formObj=f=>{const o={};for(const [k,v] of new FormData(f)){if(v==='')continue;o[k]=o[k]?o[k]+', '+v:v}return o};
// lead sending: data-leads="api" -> /api/lead (Supabase), "wa" -> WhatsApp prefill, none -> Netlify forms
(()=>{try{const q=new URLSearchParams(location.search),k=['utm_source','utm_medium','utm_campaign','utm_content','utm_term','fbclid','gclid'];if(k.some(x=>q.get(x))){const o={};k.forEach(x=>{if(q.get(x))o[x]=q.get(x)});sessionStorage.setItem('adify_utm',JSON.stringify(o))}if(sessionStorage.getItem('adify_ref')===null)sessionStorage.setItem('adify_ref',document.referrer||'')}catch(e){}})();
const waGo=(fd)=>{const H=document.documentElement,skip=['form-name','bot-field','consent'];const t=['Hi Adify Media, I filled the form on your website.'];for(const [k,v] of fd){if(!skip.includes(k)&&v)t.push(k.charAt(0).toUpperCase()+k.slice(1)+': '+v)}location.href='https://wa.me/'+H.dataset.wa+'?text='+encodeURIComponent(t.join('\n'))};
const send=f=>{const H=document.documentElement,fd=[...new FormData(f)],mode=H.dataset.leads;
if(mode==='api'){const d=formObj(f);let u={};try{u=JSON.parse(sessionStorage.getItem('adify_utm')||'{}')}catch(e){}Object.assign(d,u,{form:f.getAttribute('name')||'enquiry',page:location.pathname,referrer:sessionStorage.getItem('adify_ref')||''});
return fetch('/api/lead',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(r=>r.json()).then(r=>{if(!r.ok)throw r;return r}).catch(()=>{if(f.id!=='bookForm')waGo(fd);return null})}
if(mode==='wa'){if(f.id!=='bookForm')waGo(fd);return Promise.resolve(null)}
return fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(fd).toString()}).then(()=>null).catch(()=>null)};
const phoneOk=v=>/^[6-9]\d{9}$/.test(v.replace(/\D/g,'').slice(-10));
$$('.qform').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const n=$('[data-msg]',f),p=$('[name=phone]',f);if(p&&!phoneOk(p.value)){n.textContent='Please enter a valid 10-digit mobile number.';n.style.color='#D8431B';n.style.display='block';return}send(f);n.style.color='#178A47';n.textContent='Thank you! We will WhatsApp you within 30 minutes.';n.style.display='block';f.reset()}));
// book call
const bk=$('#bookForm');
if(bk){bk.addEventListener('submit',e=>{e.preventDefault();const er=$('.err',bk);const ok=$$('[required]',bk).every(x=>x.type==='checkbox'?x.checked:x.type==='radio'?$$(`[name="${x.name}"]`,bk).some(r=>r.checked):x.value.trim()!=='')&&phoneOk($('[name=phone]',bk).value);er.classList.toggle('on',!ok);if(!ok)return;
const d=Object.fromEntries(new FormData(bk));const bkSave=send(bk);const pay=bk.dataset.pay;const msg=`Hi Adify Media, I just booked a strategy call.%0AName: ${encodeURIComponent(d.name)}%0ABusiness: ${encodeURIComponent(d.business)}%0AService: ${encodeURIComponent(d.service)}%0APreferred: ${encodeURIComponent(d.day+' '+d.slot)}`;
$('#bkWrap').style.display='none';$('#bkDone').classList.add('on');$('#bkWa').href=`https://wa.me/${bk.dataset.wa}?text=${msg}`;bk.scrollIntoView({behavior:'smooth',block:'center'});if(pay){$('#bkPay').href=pay;$('#bkPay').style.display='';}
bkSave.then(r=>{if(r&&r.booking_id)rzp(r.booking_id,d)})})}
// Razorpay checkout for the paid call (only when the API has keys; otherwise the PAY49 link / WhatsApp stays)
function rzp(booking,d){fetch('/api/pay/order',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({booking_id:booking,name:d.name,phone:d.phone})}).then(r=>r.json()).then(o=>{if(!o.ok)return;const b=$('#bkPay');b.style.display='';b.removeAttribute('href');b.setAttribute('role','button');b.style.cursor='pointer';
const open=()=>{const go=()=>new window.Razorpay({key:o.key_id,amount:o.amount,currency:o.currency,order_id:o.order_id,name:'Adify Media',description:'Growth strategy call',prefill:o.prefill,theme:{color:'#3A63F3'},
handler:p=>fetch('/api/pay/verify',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(p)}).then(r=>r.json()).then(v=>{const box=$('#bkDone');if(v.ok){$('h3',box).textContent='Payment received. Your call is booked!';$('p.mute',box).textContent="We'll WhatsApp you the meeting link and confirm your slot shortly.";b.style.display='none';$('#bkWa').style.display='';const n=$('#bkNote');if(n)n.style.display='none'}})}).open();
if(window.Razorpay)return go();const s=document.createElement('script');s.src='https://checkout.razorpay.com/v1/checkout.js';s.onload=go;document.head.appendChild(s)};
b.onclick=e=>{e.preventDefault();open()};open()}).catch(()=>{})}

// live dashboard
const cv=$('#dChart');
if(cv){const pts=[18,22,19,27,25,31,29,36,34,41,39,47,45,52];const draw=()=>{const w=cv.clientWidth,h=150,mx=60,st=w/(pts.length-1);cv.setAttribute('viewBox',`0 0 ${w} ${h}`);
const xy=pts.map((v,k)=>[k*st,h-10-(v/mx)*(h-24)]);const d=xy.map((p,k)=>(k?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)).join(' ');
cv.innerHTML=`<defs><linearGradient id="gA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F5BC8" stop-opacity=".25"/><stop offset="1" stop-color="#2F5BC8" stop-opacity="0"/></linearGradient></defs>${[.25,.5,.75].map(f=>`<line x1="0" x2="${w}" y1="${h*f}" y2="${h*f}" stroke="#EEF0F5"/>`).join('')}<path d="${d} L ${w} ${h} L 0 ${h} Z" fill="url(#gA)"/><path d="${d}" fill="none" stroke="#2F5BC8" stroke-width="2.5" stroke-linejoin="round"/><circle cx="${xy.at(-1)[0]-4}" cy="${xy.at(-1)[1]}" r="5" fill="#2F5BC8" stroke="#fff" stroke-width="2"/>`};
const ro=new ResizeObserver(draw);ro.observe(cv);
const leads=[['P','Priya S.','Real estate enquiry · Jaipur'],['R','Rahul M.','Clinic appointment · Udaipur'],['A','Anjali K.','Coaching admission · Kota'],['V','Vikram T.','Interior design quote · Jodhpur']];let k=0;const tt=$('#dToast'),lc=$('#dLeads');
if(!calm)setInterval(()=>{tt.classList.add('hide');setTimeout(()=>{k=(k+1)%leads.length;const L=leads[k];$('.av',tt).textContent=L[0];$('b',tt).textContent='New lead: '+L[1];$('span',tt).textContent=L[2];tt.classList.remove('hide');lc.textContent=(+lc.textContent.replace(/\D/g,'')+1).toLocaleString('en-IN');pts.push(pts.at(-1)+Math.round(Math.random()*6-2));pts.shift();draw()},450)},3800)}
}
{
const f=document.getElementById('lfeed'),c=document.getElementById('lCount');
if(f&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
const L=[['Rahul · Rajsamand','Ad dekha, acne treatment ka price kya hai?','Hi Rahul! Consultation is free. Sending you the price list now.'],['Anjali · Udaipur','Can I book for my mother too?','Of course! Two slots booked for Sunday 12 PM.'],['Vikram · Nathdwara','Do you do laser hair removal?','Yes! 6 sessions package. Want a free patch test?'],['Sneha · Udaipur','Saturday 4 PM confirm please','Confirmed, Sneha. See you Saturday!']];let k=0;
const add=(h)=>{const d=document.createElement('div');d.className='msg'+(h.me?' me':'');if(h.who){const b=document.createElement('b');b.textContent=h.who;d.append(b)}d.append(h.t);f.append(d);while(f.children.length>4)f.firstElementChild.remove()};
setInterval(()=>{const m=L[k++%L.length];add({who:m[0],t:m[1]});c.textContent=(+c.textContent.replace(/\D/g,'')+1).toLocaleString('en-IN');setTimeout(()=>add({me:1,t:m[2]}),1300)},4200)}
}

{
const r=document.querySelector('.rot');
if(r&&!matchMedia('(prefers-reduced-motion: reduce)').matches){const w=(r.dataset.words||'').split('|');let i=0;setInterval(()=>{i=(i+1)%w.length;r.classList.remove('sw');void r.offsetWidth;r.textContent=w[i];r.classList.add('sw')},2200)}
}

/* ===== v5 motion layer ===== */
{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const H=document.documentElement;
if(/book-call/.test(location.pathname))H.classList.add('onbook');

// auto-enhance headings on inner pages
$$('.phero h1').forEach(h=>h.classList.add('rv-split','gt'));
$$('.sec .head h2,.sec>.wrap>h2').forEach(h=>{h.classList.add('rv-split');if(!h.closest('.dark,.blue,.cta,.chead')){h.classList.add('gt');h.style.color=''}});
// split headings into words
$$('.rv-split').forEach(h=>{
  const parts=[];
  [...h.childNodes].forEach(n=>{
    if(n.nodeType===3){n.textContent.split(/(\s+)/).forEach(t=>{if(t)parts.push(t)})}
    else parts.push(n);
  });
  h.textContent='';let i=0;
  parts.forEach(p=>{
    if(typeof p==='string'&&/^\s+$/.test(p)){h.append(' ');return}
    const w=document.createElement('span');w.className='w';const s=document.createElement('span');s.style.setProperty('--i',i++);
    if(typeof p==='string')s.textContent=p;else s.append(p);
    w.append(s);h.append(w);
  });
});
// continuous gradient across split words
const fitGrad=()=>$$('.rv-split.gt').forEach(h=>{const W=h.offsetWidth,L=h.getBoundingClientRect().left;$$('.w>span',h).forEach(s=>{const r=s.getBoundingClientRect();s.style.backgroundSize=W+'px 100%';s.style.backgroundPosition=(L-r.left)+'px 0'})});
fitGrad();addEventListener('resize',fitGrad);if(document.fonts)document.fonts.ready.then(fitGrad);

// stagger indexes
$$('.ig-g,.m-flow,.bars2').forEach(g=>[...g.children].forEach((c,k)=>c.style.setProperty('--d',k)));

// reveal
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.18,rootMargin:'0px 0px -6% 0px'});
$$('.rv-split,.rv-zoom,.ul').forEach(el=>io.observe(el));
if(calm)$$('.rv-split,.rv-zoom,.ul').forEach(el=>el.classList.add('in'));

// typed search
const ty=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;ty.unobserve(e.target);const el=e.target,t=el.dataset.type;el.textContent='';let k=0;const step=()=>{el.textContent=t.slice(0,++k);if(k<t.length)setTimeout(step,70)};setTimeout(step,500)}),{threshold:.6});
if(!calm)$$('.typed').forEach(el=>ty.observe(el));

// cursor glow
$$('.glowcard').forEach(c=>{if(!$('.glow',c))return;c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect();c.style.setProperty('--gx',(e.clientX-r.left)+'px');c.style.setProperty('--gy',(e.clientY-r.top)+'px')})});

// case study scroller
const items=$$('.citem'),vis=$$('.cstick .cvis');
if(items.length){const ci=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const i=e.target.dataset.i;items.forEach(x=>x.classList.toggle('on',x===e.target));vis.forEach(v=>v.classList.toggle('on',v.dataset.i===i))}),{rootMargin:'-45% 0px -45% 0px'});items.forEach(x=>ci.observe(x));items[0].classList.add('on')}

// dot nav
const ds=$$('[data-dot]');
if(ds.length>2){const nav=document.createElement('nav');nav.className='dots';nav.setAttribute('aria-label','Page sections');
  ds.forEach((s,k)=>{if(!s.id)s.id='sec-'+k;const a=document.createElement('a');a.href='#'+s.id;a.innerHTML='<span>'+s.dataset.dot+'</span>';a.setAttribute('aria-label',s.dataset.dot);nav.append(a)});
  document.body.append(nav);const links=$$('a',nav);
  const di=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const k=ds.indexOf(e.target);links.forEach((l,j)=>l.classList.toggle('on',j===k))}}),{rootMargin:'-40% 0px -55% 0px'});ds.forEach(s=>di.observe(s))}

// scroll-linked: header, action bar, section cards, process line
const cards=$$('.sec>.wrap'),bar=$('.mbar'),ps=$('.psteps'),steps=$$('.pstep'),line=$('.pline i'),foot=$('footer');
let tick=false;
const run=()=>{tick=false;const y=scrollY,vh=innerHeight;
  H.classList.toggle('scrolled',y>24);
  if(bar){const nearEnd=foot&&foot.getBoundingClientRect().top<vh-40;bar.classList.toggle('show',y>vh*.6&&!nearEnd)}
  if(!calm&&innerWidth>720)cards.forEach(c=>{const r=c.getBoundingClientRect();if(r.top>vh||r.bottom<0)return;const p=Math.min(1,Math.max(0,(vh-r.top)/(vh*.55)));if(p>=1){c.style.transform='';return}const e=1-Math.pow(1-p,3);c.style.transform='translateY('+((1-e)*50)+'px) scale('+(.94+.06*e)+')'});
  if(ps&&line){const r=ps.getBoundingClientRect();const p=Math.min(1,Math.max(0,(vh*.6-r.top)/r.height));line.style.height=(p*100)+'%';steps.forEach(s=>s.classList.toggle('on',s.getBoundingClientRect().top<vh*.6))}
};
addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(run)}},{passive:true});run();

// close mobile menu on link tap
$$('.mnav a').forEach(a=>a.addEventListener('click',()=>{const m=$('.mnav');if(m)m.classList.remove('open');const b=$('.burger');if(b)b.setAttribute('aria-expanded','false')}));
}
