import re,os,shutil,json
L='/home/claude/lp48/site/';E='/home/claude/en-site/';I='/home/claude/i18n/'
OV={'en':{'img/logo-ia.png':E+'logo/logo-ai.png','img/logo-ia-claro.png':E+'logo/logo-ai-light.png','media/vsl-en.mp4':E+'hero/web.mp4','img/vsl-en-capa.jpg':E+'hero/web.jpg','img/mov-planta-apartamento.jpg':E+'mov/plan-to-apartment.jpg','img/mov-projeto-casa.jpg':E+'mov/plan-to-house.jpg','media/mov-planta-apartamento.mp4':E+'mov/plan-to-apartment.mp4','media/mov-projeto-casa.mp4':E+'mov/plan-to-house.mp4',**{f'img/aula-en-{k}.jpg':E+f'lessons/lesson-{k}.jpg' for k in range(1,5)}},
'es':{'img/logo-ia.png':I+'les/logo-ai.png','img/logo-ia-claro.png':I+'les/logo-ai-light.png','img/mov-planta-apartamento.jpg':I+'mes/plan-to-apartment.jpg','img/mov-projeto-casa.jpg':I+'mes/plan-to-house.jpg','media/mov-planta-apartamento.mp4':I+'mes/plan-to-apartment.mp4','media/mov-projeto-casa.mp4':I+'mes/plan-to-house.mp4'}}
TT={'en':('Prévia em inglês · AI for Architects','Preview of the English landing page for the AI for Architects guide: workflows, price, guarantee and questions, in a light architectural drawing style.'),'es':('Prévia em espanhol · IA para Arquitectos','Prévia da página em espanhol do guia IA para Arquitectos: workflows, preço, garantia e perguntas, em estilo de prancha de arquitetura.')}
for lg in('en','es'):
    P=f'{I}prev-{lg}/';shutil.rmtree(P,ignore_errors=True);os.makedirs(P)
    t=open(f'{I}{lg}.html',encoding='utf-8').read()
    t=re.sub(r'<script type="application/ld\+json">[\s\S]*?</script>','',t);t=re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n?','',t);t=re.sub(r'<meta (property="og|name="twitter)[^>]*>\n?','',t)
    t=re.sub(r'href="/(?!/)[^"]*"','href="#inicio"',t)
    t=re.sub(r'<title>.*?</title>',f'<title>{TT[lg][0]}</title><meta name="claude:search" content="{TT[lg][1]}"><meta name="robots" content="noindex">',t,count=1)
    rel=sorted(set(re.findall(r'(?<![\w/.:-])((?:img|media)/[\w./-]+\.(?:mp4|webp|jpe?g|png|svg|mp3))',t)));fs=[{'as':'index.html','path':P+'index.html'}];tot=0
    for r in rel:
        s=OV[lg].get(r,L+r)
        if not os.path.exists(s):print(lg,'FALTA',r);continue
        os.makedirs(os.path.dirname(P+r),exist_ok=True);shutil.copy(s,P+r);tot+=os.path.getsize(s);fs.append({'as':r,'path':P+r})
    open(P+'index.html','w',encoding='utf-8').write(t);json.dump(fs,open(f'{I}files-{lg}.json','w'));print(lg,len(fs),round(tot/1e6,1))
