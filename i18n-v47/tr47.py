import re,sys,json,html,os,shutil,glob
sys.path[:0]=['/home/claude/ugc-int/tr','/home/claude/i18n']
from dict import T; from dict36 import T36; from t47 import N,A
SRC=open('/home/claude/lp48/site/index.html',encoding='utf-8').read()
C={'en':dict(col=1,cur='$',chk='https://pay.kiwify.com/OZZOnyr',kit='https://pay.kiwify.com/y4DGAbG',kp='29',loc='en-US',vals=('49','49','29','29','19','175'),
 kbtn='Get the kit for $29',
 vsl='Video, about 50 seconds: an AI-generated presenter talks about the hours lost in SketchUp and AutoCAD, shows a 3D model becoming a presentation render in 17.6 seconds in Gemini, and explains the AI for Architects guide',
 pre='10-second video, dramatization with an AI-generated presenter: ',
 ugc=dict(sexta='Friday, 6 p.m., the client wants a new version by tomorrow; it used to be panic, now it takes 15 minutes.',processo='The colleague who delivers everything fast is not more talented; she just has the process.',manual='AI is not a complicated tech course: the guide is a process manual with ready-made prompts, for $27.'),
 etapa=['Lot','Site plan','Massing','Foundation','Structure','Facade','Landscaping','Handover'],les=['uvZzQ0oLCTA','kCt5ewfkeeE','kPFew6ctUC8','a8ouZSjq3wo'],
 title='AI for Architects — 3D renders in 15 min, proposals in 24h | Guide + prompts',desc='Artificial intelligence for architects: 3D renders in 15 minutes, 7 workflows, a prompt pack and a 7-day guarantee. $27.',
 wa='Hi! I have a question about the AI for Architects guide.'),
'es':dict(col=2,cur='US$ ',chk='https://pay.kiwify.com/yySS7sM',kit='https://pay.kiwify.com/UDbKrpo',kp='15',loc='es',vals=('49','49','29','29','19','175'),
 kbtn='Quiero el kit por US$ 15',
 vsl='Video de unos 50 segundos: una presentadora generada con IA habla de las horas perdidas en SketchUp y AutoCAD, muestra en Gemini un modelo 3D convirtiéndose en render de presentación en 17,6 segundos y explica la guía IA para Arquitectos',
 pre='Video de 10 segundos, dramatización con presentadora creada con IA: ',
 ugc=dict(sexta='Viernes, 6 de la tarde, el cliente pide otra versión para mañana; antes era pánico, ahora son 15 minutos.',processo='La colega que entrega todo rápido no tiene más talento: solo tiene el proceso.',manual='La IA no es un curso de tecnología complicado: la guía es un manual de procesos con prompts listos, por US$ 17.'),
 etapa=['Terreno','Implantación','Volumetría','Cimentación','Estructura','Fachada','Paisajismo','Entrega'],les=['6QGkspGzP-Q','SuNP7xbw-IA','rXiZxB5fkKM','W2mTd6PNrGE'],
 title='IA para Arquitectos — Render 3D en 15 min, propuesta en 24 h | Guía + prompts',desc='Inteligencia artificial para arquitectos: render 3D en 15 minutos, 7 workflows, pack de prompts y garantía de 7 días. US$ 17.',
 wa='¡Hola! Tengo una duda sobre la guía IA para Arquitectos.')}
norm=lambda s:re.sub(r'\s+',' ',s.replace('\u00a0',' ')).strip()
def one(t,p,r,n=1,f=re.S):
    t,k=re.subn(p,(lambda m:r) if isinstance(r,str) else r,t,flags=f);assert k==n,(p[:80],k);return t
def build(lg):
    c=C[lg];t=SRC
    # estrutura: só o que existe neste idioma
    K=t.count('<template id="prova-social-oculta"');t=one(t,r'\s*<template id="prova-social-oculta">.*?</template>','',K)
    t=one(t,r'\s*<div class="kitx kitx-t">.*?(?=\s*<div class="kitx kitx-2">)','')
    t=one(t,r'\s*<a class="guias kitpage".*?</a>(?=\s*</div>\s*</section>)','')
    t=one(t,r'\s*<div class="kjt" id="kit-junto">.*?(?=\s*</div>\s*</section>)','')
    t=one(t,r'<p class="small kitx-n">.*?</p>','')
    t=one(t,r'<a class="btn line kitpage" href="/kit-apresentacao/"[^>]*>.*?</a>',f'<a class="btn line kitcta" href="{c["kit"]}" target="_blank" rel="noopener" data-loc="complemento">{c["kbtn"]}</a>')
    t=one(t,r'<span class="cat">.*?</span>','')
    t=re.sub(r' <a href="/kit-apresentacao/">[^<]*</a>\.','',t)
    # moeda e links no script
    t=t.replace("const fmt=n=>'R$ '+Math.round(n).toLocaleString('pt-BR');",f"const fmt=n=>'{c['cur']}'+Math.round(n).toLocaleString('en-US');");assert 'pt-BR' not in t[t.index('const fmt'):t.index('const fmt')+90]
    t=t.replace('https://pay.kiwify.com.br/jh2XQmE',c['chk'])
    t=t.replace("['Terreno','Implantação','Volumetria','Fundação','Estrutura','Fachada','Paisagismo','Entrega']",json.dumps(c['etapa'],ensure_ascii=False).replace('"',"'"))
    for x,en,es in(('Tocar o vídeo da obra','Play the build video','Reproducir el video de la obra'),('Pausar o vídeo da obra','Pause the build video','Pausar el video de la obra'),('<span>Tocar</span>','<span>Play</span>','<span>Reproducir</span>'),('<span>Pausar</span>','<span>Pause</span>','<span>Pausar</span>'),('Som ligado','Sound on','Sonido activado'),('Ativar som','Turn sound on','Activar sonido')):
        parts_=re.split(r'(<script(?! type)[\s\S]*?</script>)',t);t=''.join(p.replace(x,en if lg=='en' else es) if p.startswith('<script') else p for p in parts_)
    # mídia
    t=t.replace('media/vsl-arquiteta-2027.mp4',f'media/vsl-{lg}.mp4').replace('img/vsl-arquiteta-dez-2026-capa.jpg',f'img/vsl-{lg}-capa.jpg')
    t=one(t,r'aria-label="Vídeo de 32 segundos:[^"]*"',f'aria-label="{c["vsl"]}"')
    for s in('sexta','processo','manual'):
        t=t.replace(f'media/ugc-cena-{s}.mp4',f'media/ugc-{lg}-{s}.mp4').replace(f'img/ugc-oferta-{s}.jpg',f'img/ugc-{lg}-{s}.jpg')
        t=one(t,r'(<figure class="ugc" data-ugc="'+s+r'">[\s\S]*?aria-label=")Vídeo de 10 segundos[^"]*"',lambda m:m.group(1)+c['pre']+c['ugc'][s]+'"')
    for k,(p,e) in enumerate(zip(['bGplUS2sgR4','j4pQ9WQ7thg','jms9rSBkmL0','GgITazi93dQ'],c['les']),1):
        t=t.replace(f'watch?v={p}',f'watch?v={e}').replace(f'img/aula-{p}.jpg',f'img/aula-{lg}-{k}.jpg')
    t=t.replace('img/kit-capa-600.jpg',f'img/kit-capa-{lg}-600.jpg').replace('img/kit-capa.jpg',f'img/kit-capa-{lg}.jpg')
    # calculadora
    t=one(t,r'<output id="oqh" for="qh">R\$.150</output></label><input type="range" id="qh" min="50" max="500" step="10" value="150"><div class="ticks tech"><span>R\$.50</span><span>R\$.500</span></div>',f'<output id="oqh" for="qh">{c["cur"]}50</output></label><input type="range" id="qh" min="20" max="200" step="5" value="50"><div class="ticks tech"><span>{c["cur"]}20</span><span>{c["cur"]}200</span></div>')
    t=one(t,r'<b id="rm">[^<]*',f'<b id="rm">{c["cur"]}2,000');t=one(t,r'<b id="ry">[^<]*',f'<b id="ry">{c["cur"]}24,000')
    q=t.index('id="oferta"');h,b=t[:q],t[q:]
    for pt,new in zip(['98','98','68','68','48','380'],c['vals']):
        b,k=re.subn(r'>R\$.'+pt+r'<',f'>{c["cur"]}{new}<',b,count=1);assert k==1,pt
    b=one(b,r'<b><sup>R\$</sup>97</b>',f'<b><sup>{c["cur"].strip()}</sup>{17 if lg=="es" else 27}</b>');t=h+b
    # textos: nós exatos primeiro (protegidos), depois o dicionário antigo
    ex={norm(p[0]):p[c['col']] for p in T36+T if '<' not in p[0]};ex.update({norm(p[0]):p[c['col']] for p in N})
    at={norm(p[0]):p[c['col']] for p in T36+T+A if '<' not in p[0]};at.update({norm(p[0]):p[c['col']] for p in A})
    raw=sorted([(p[0],p[c['col']]) for p in T36+T if '<' in p[0]],key=lambda x:-len(x[0]))
    sub=sorted([(p[0],p[c['col']]) for p in T36+T if '<' not in p[0] and len(p[0])>12],key=lambda x:-len(x[0]))
    falta=[]
    parts=re.split(r'(<script[\s\S]*?</script>|<style[\s\S]*?</style>)',t)
    for i in range(0,len(parts),2):
        s=re.sub(r'<!--(?!\[)[\s\S]*?-->','',parts[i]).replace('\u00a0',' ')
        for x,y in raw:s=s.replace(x,y)
        toks=re.split(r'(<[^>]+>)',s)
        for j,k in enumerate(toks):
            if k.startswith('<'):
                def fa(m):
                    v=norm(html.unescape(m.group(2)));r=at.get(v)
                    if r is None:
                        r=v
                        for x,y in sub:r=r.replace(x,y)
                    if r==v and re.search('[a-zA-Z]{3}',v):falta.append('@'+v)
                    return f'{m.group(1)}="{html.escape(r,quote=True)}"'
                toks[j]=re.sub(r'\b(alt|aria-label)="([^"]*)"',fa,k);continue
            v=norm(html.unescape(k))
            if not v:continue
            r=ex.get(v)
            if r is None:
                r=v
                for x,y in sub:r=r.replace(x,y)
                if r==v and re.search('[a-zA-ZÀ-ú]{2}',v):falta.append(v)
            l=re.match(r'\s*',k).group(0);z=re.search(r'\s*$',k).group(0);toks[j]=l+html.escape(r,quote=False)+z
        parts[i]=''.join(toks)
    t=''.join(parts)
    t=t.replace('<html lang="pt-BR"',f'<html lang="{lg}"')
    t=re.sub(r'<title>.*?</title>',f'<title>{c["title"]}</title>',t,1);t=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+c['desc'],t,1)
    from urllib.parse import quote
    t=re.sub(r'(api\.whatsapp\.com/send\?phone=5543996969874&amp;text=)[^"]*',lambda m:m.group(1)+quote(c['wa']),t)
    if lg=='en':t=t.replace('>Briefing<','>Brief<').replace('A 90 m² apartment','A 970 sq ft apartment')
    t=re.sub(r'(<span class="tel">)[^<]*',r'\1+55 43 99696-9874',t)
    t=t.replace('Resumo para IAs','Summary for AI assistants' if lg=='en' else 'Resumen para IA').replace('finding out a competitor closed in 1.','finding out a competitor closed in one day.').replace('<span>Briefing</span>','<span>Brief</span>' if lg=='en' else '<span>Briefing</span>')
    return t,falta
if __name__=='__main__':
    for lg in('en','es'):
        t,f=build(lg);open(f'/home/claude/i18n/{lg}.html','w',encoding='utf-8').write(t);print('==',lg,len(t));print('\n'.join(dict.fromkeys(f)))
