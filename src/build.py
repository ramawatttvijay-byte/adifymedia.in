import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import p_home,p_services,p_pricing,p_rest,p_new
out=os.path.join(os.path.dirname(__file__),'..','dist')
for sub in ('css','js'): os.makedirs(os.path.join(out,sub),exist_ok=True)
pages={'index.html':p_home.page,'services.html':p_services.page,'pricing.html':p_pricing.page,'work.html':p_rest.work,'about.html':p_rest.about,'faq.html':p_rest.faqp,'free-audit.html':p_rest.audit,'book-call.html':p_new.book,'contact.html':p_new.contact,'start.html':p_new.start,'payment-success.html':p_new.paid,'404.html':(lambda:p_new.notfound().replace('<head>','<head><base href="/">',1)),**{f'{k}.html':(lambda k=k:p_new.legal(k)) for k in p_new.LEGAL}}
for f,fn in pages.items():
    open(os.path.join(out,f),'w').write(fn());print(f)
d=os.path.dirname(__file__)
open(os.path.join(out,'css','site.css'),'w').write(open(os.path.join(d,'base.css')).read()+'\n'+open(os.path.join(d,'v5.css')).read())
open(os.path.join(out,'js','site.js'),'w').write(open(os.path.join(d,'base.js')).read()+'\n'+open(os.path.join(d,'v5.js')).read())
open(os.path.join(out,'admin.html'),'w').write(open(os.path.join(d,'admin.html')).read());print('admin.html')
