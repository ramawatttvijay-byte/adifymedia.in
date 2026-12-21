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
