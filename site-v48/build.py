import re,json,html
SRC='/home/claude/lp46/site/index.html';t=open(SRC,encoding='utf-8').read()
CK='https://pay.kiwify.com.br/jh2XQmE'
def one(s,a,b,n=1):
    assert s.count(a)>=1,('nao achei',a[:80]); 
    if n: assert s.count(a)==n,(s.count(a),a[:80])
    return s.replace(a,b)
# ---------- CSS: .h2/.h3 valem como h2/h3 (títulos visuais fora do sumário) ----------
def dup(css):
    def f(m):
        sel,body=m.group(1),m.group(2)
        if '@' in sel or not re.search(r'(?<![\w.#-])h[23](?![\w-])',sel):return m.group(0)
        parts=re.split(r',(?![^()]*\))',sel);ext=[]
        for p in parts:
            if re.search(r'(?<![\w.#-])h[23](?![\w-])',p): ext.append(re.sub(r'(?<![\w.#-])h([23])(?![\w-])',r'.h\1',p).strip())
        return sel.rstrip()+','+','.join(ext)+'{'+body+'}'
    return re.sub(r'([^{}]+)\{([^{}]*)\}',f,css)
t=re.sub(r'(<style[^>]*>)(.*?)(</style>)',lambda m:m.group(1)+dup(m.group(2))+m.group(3),t,flags=re.S)
NOVO=open('/home/claude/lp47/novo.css',encoding='utf-8').read()
k=t.rindex('</style>',0,t.index('</head>'));t=t[:k]+NOVO+t[k:]
# ---------- separa as seções ----------
m0=t.index('<main id="conteudo">');m1=t.index('</main>')
S={}
for i in ['inicio','problema','conta','memorial','metodo','pranchas','prova','casos','aulas','autor','rotina','oferta','complementos','faq','fim']:
    a=t.rfind('<section',0,t.index(f'id="{i}"',m0));b=t.index('</section>',a)+10;S[i]=t[a:b]
rest=t[m0+len('<main id="conteudo">'):m1]
for s in S.values(): rest=rest.replace(s,'')
sobra=re.sub(r'<!--.*?-->','',rest,flags=re.S).strip();assert not sobra,sobra[:200]
PRECO='<span class="pv">De <s>R$ 97</s> por <b>R$ 48,50</b></span>'
MICRO='<p class="micro tech">Compra protegida · Garantia incondicional de 7 dias · Acesso imediato</p>'
def conta_reg(onde):
    return f'''<div class="cont" data-cont role="timer" aria-label="A oferta de R$ 48,50 termina em 31 de dezembro de 2026, às 23h59">
          <span class="cont-t">A oferta de R$ 48,50 termina em <b>31/12, às 23h59</b></span>
          <span class="cont-n" aria-hidden="true" hidden><span><b data-d>00</b>dias</span><span><b data-h>00</b>h</span><span><b data-m>00</b>min</span><span><b data-s>00</b>s</span></span>
        </div>'''
SEAL='<span class="selo7"><b>7</b><span>Garantia incondicional de 7 dias</span></span>'
# ---------- abertura ----------
h=S['inicio']
a=h.index('<h1 id="h1">');b=h.index('<ul class="ganho">')
h=h[:a]+f'''<p class="eyebrow dtl"><b aria-hidden="true" data-n="01"></b><span>IA para arquitetos e designers de interiores</span><i aria-hidden="true" data-n="A-01"></i></p>
        <h1 id="h1">Recupere <span class="ast">40 horas por mês</span> com IA: <em>render 3D em 15 minutos, proposta comercial em 24 horas e moodboard em 1 hora</em></h1>
        <p class="lead">Guia prático de inteligência artificial para arquitetos: 7 workflows prontos, pack de prompts, 4 vídeo-aulas e templates. <strong>A IA executa; você dirige o projeto.</strong></p>
        <div class="compra" id="compra">
          <div class="compra-l">{PRECO}<a class="btn cta" href="{CK}" data-loc="hero">Garantir meu acesso</a></div>
          <span class="parc">ou 12x de R$ 5,02 no cartão</span>
          <div class="compra-s">{SEAL}{conta_reg('hero')}</div>
          {MICRO}
        </div>
        '''+h[b:]
a=h.index('<span class="oferta tech">');b=h.index('<p class="vsl-ia">');h=h[:a]+h[b:]
h=one(h,'<p class="assist tech">Veja no vídeo a foto do ambiente virar render 3D</p>','<p class="nota-h">* Estimativa dos workflows do guia para um escritório com 2 projetos por mês. O resultado depende do volume e da prática.</p>')
h=one(h,'<b>01 / 12</b>','<b>01 / 14</b>');h=one(h,'<b>24</b></div>','<b>25</b></div>')
S['inicio']=h
# ---------- prova social (oculta: fica dentro de <template>, não aparece nem é indexada) ----------
PROVA='''<!-- PROVA SOCIAL: OCULTA. Só publicar com dados reais entregues pelo Marcos.
     Para ligar: preencher cada [PREENCHER COM DADO REAL] e trocar <template id="prova-social-oculta"> ... </template> pelo conteúdo. -->
<template id="prova-social-oculta">
<section class="band soft gut" id="depoimentos" aria-label="Quem já usa o guia">
  <div class="wrap">
    <p class="ps-n"><b>[PREENCHER COM DADO REAL]</b> arquitetos e designers já compraram o guia</p>
    <div class="ps-g">
      <figure class="ps-c"><img src="[PREENCHER COM DADO REAL: print 1]" alt="[PREENCHER COM DADO REAL]"><blockquote>[PREENCHER COM DADO REAL: depoimento 1]</blockquote><figcaption>[PREENCHER COM DADO REAL: nome, cidade, com autorização]</figcaption></figure>
      <figure class="ps-c"><img src="[PREENCHER COM DADO REAL: print 2]" alt="[PREENCHER COM DADO REAL]"><blockquote>[PREENCHER COM DADO REAL: depoimento 2]</blockquote><figcaption>[PREENCHER COM DADO REAL: nome, cidade, com autorização]</figcaption></figure>
      <figure class="ps-c"><img src="[PREENCHER COM DADO REAL: print 3]" alt="[PREENCHER COM DADO REAL]"><blockquote>[PREENCHER COM DADO REAL: depoimento 3]</blockquote><figcaption>[PREENCHER COM DADO REAL: nome, cidade, com autorização]</figcaption></figure>
    </div>
  </div>
</section>
</template>'''
H2=re.compile(r'<h2([^>]*)>(.*?)</h2>',re.S)
def h2_p(s): return H2.sub(lambda m:f'<p class="h2"{m.group(1)}>{m.group(2)}</p>',s,1)
def h2_h3(s,n=1): return H2.sub(lambda m:f'<h3 class="h2{" ty" if "ty" in m.group(1) else ""}"{re.sub(chr(32)+"class=.ty.","",m.group(1))}>{m.group(2)}</h3>',s,n)
def h2_txt(s,novo): return H2.sub(lambda m:f'<h2>{novo}</h2>',s,1)
S['problema']=h2_p(S['problema'])
# ---------- H2 1: render (W01) ----------
p=S['prova'];p=h2_txt(p,'Render 3D com IA <em>em 15 minutos</em>')
p=one(p,'<span>A prova</span>','<span>Workflow 01</span>')
p=one(p,'<p>Três workflows do guia, com a entrada que você já tem e a imagem que sai no final. Mesmo arquivo, mesma geometria.</p>','<p>O W01 transforma o seu modelo 3D em render de apresentação e respeita a sua geometria: o que levava cerca de 4 horas sai em cerca de 15 minutos. Arraste para comparar. Nas outras abas, o W02 e o W03 fazem o mesmo com a foto de uma peça e com a foto do imóvel.</p>')
a=p.index('<div class="mov" id="movimento">');b=p.rindex('</div>\n</section>') if '</div>\n</section>' in p else p.rindex('</div>',0,p.rindex('</section>'))
MOV=p[a:b].rstrip();p=p[:a]+f'''<div class="wf-cta"><a class="btn cta" href="{CK}" data-loc="w01">Quero fazer meu render com IA</a><a class="aula-l aula" data-aula="1" href="https://www.youtube.com/watch?v=bGplUS2sgR4" target="_blank" rel="noopener">Ver a aula 1, do render</a></div>
  '''+p[b:]
S['prova']=p
# ---------- H2 2 e 3: proposta (W05) e moodboard (W04) ----------
def wf(id_,cls,rot,h2,de,ate,lab,txt,passos,leva,aula,url,img,tit,loc,cta):
    li=''.join(f'<li>{x}</li>' for x in passos)
    return f'''<section class="band {cls} gut" id="{id_}">
  <div class="wrap">
    <div class="wf">
      <div class="wf-t">
        <span class="eyebrow dtl"><b aria-hidden="true">00</b><span>{rot}</span><i aria-hidden="true">A-00</i></span>
        <h2>{h2}</h2>
        <p class="wf-p">{txt}</p>
        <ol class="wf-l">{li}</ol>
        <p class="wf-v"><span class="tech">Você leva</span>{leva}</p>
        <div class="wf-cta"><a class="btn cta" href="{CK}" data-loc="{loc}">{cta}</a></div>
      </div>
      <div class="wf-r">
        <div class="wf-n" aria-label="{lab}: de {de} para {ate}"><span class="tech">{lab}</span><span class="wf-c"><s>{de}</s><i aria-hidden="true"></i><b>{ate}</b></span></div>
        <a class="aula" data-aula="{aula}" href="{url}" target="_blank" rel="noopener"><span class="th"><img src="{img}" alt="{tit}" width="480" height="360" loading="lazy"></span><span class="tech">Aula {aula} · veja sendo feito na tela</span></a>
      </div>
    </div>
  </div>
</section>'''
PROP=wf('proposta','soft','Workflow 05','Proposta comercial que fecha <em>em 24 horas</em>','5 dias','24 h','Proposta',
 'Quem responde primeiro sai na frente. O W05 parte de um arquivo-mestre com o jeito do seu escritório: a IA redige a proposta de cada cliente e você revisa antes de enviar.',
 ['Preencha o arquivo-mestre uma única vez, com serviços, etapas, honorários e condições do escritório.','Cole o arquivo-mestre e o resumo da conversa no prompt do guia: a proposta sai redigida.','Revise valores e prazos e envie. Os follow-ups dos dias 2 e 5 já têm prompt pronto.'],
 'Arquivo-mestre, modelo de proposta e follow-ups.',3,'https://www.youtube.com/watch?v=jms9rSBkmL0','img/aula-jms9rSBkmL0.jpg','Miniatura da aula 3: proposta comercial que fecha em 24 horas','w05','Quero o modelo de proposta')
MOOD=wf('moodboard','blue','Workflow 04','Do briefing ao moodboard <em>aprovado em 1 hora</em>','1 semana','1 h','Briefing e moodboard',
 'As anotações da primeira reunião viram programa de necessidades e três direções de conceito, cada uma com o seu moodboard. Você chega à segunda reunião com três caminhos claros para o cliente escolher.',
 ['Siga o roteiro de briefing na reunião com o cliente.','Com o prompt do W04, as respostas viram programa de necessidades.','Peça três direções de conceito e gere as imagens do moodboard de cada uma.'],
 'Roteiro de briefing e exemplo completo.',2,'https://www.youtube.com/watch?v=j4pQ9WQ7thg','img/aula-j4pQ9WQ7thg.jpg','Miniatura da aula 2: do briefing ao moodboard aprovado em 1 hora','w04','Quero o roteiro de briefing')
# ---------- H2 4: tour e apresentação ----------
c=S['complementos'];c=h2_txt(c,'Tour animado e apresentação <em>que vendem o projeto</em>')
c=one(c,'<span>Outros guias</span>','<span>Tour e apresentação</span>')
c=one(c,'<p>O guia ensina a produzir as imagens. Dois produtos à parte completam o caminho: o Kit de Apresentação, para fechar com o cliente, e o Tour Animado, para mostrar o projeto em vídeo.</p>','<p>O guia ensina a produzir as imagens que você vê aqui. Para ir além, há dois produtos opcionais, <strong>vendidos à parte</strong>: o Tour Animado, para mostrar o projeto em vídeo, e o Kit de Apresentação, para fechar com o cliente.</p>')
x=c.index('<div class="kitx">');y=c.index('<div class="kitx kitx-2">');z=c.index('<a class="guias kitpage"')
kit,tour,cat=c[x:y],c[y:z],c[z:]
kit=re.sub(r'<div class="kitx-v">.*?</div>','<span class="apt tech">Vendido à parte</span>',kit,1,flags=re.S)
kit=re.sub(r'\s*<a class="kitx-m tech kitcta".*?</a>','',kit,1,flags=re.S)
kit=one(kit,'Vai levar o guia? Na tela de pagamento dele, o kit entra pela metade do preço: R$ 33,50.','Vai levar o guia? O kit entra pela metade do preço na tela de pagamento.')
tour=re.sub(r'<div class="kitx-v">.*?</div>','<span class="apt tech">Vendido à parte</span>',tour,1,flags=re.S)
kit=kit.replace('class="kitx"','class="kitx kitx-2"',1).replace('kitx-f"','kitx-f esc"',1);tour=tour.replace('class="kitx kitx-2"','class="kitx kitx-t"',1)
cat=one(cat,'3 guias para arquitetos e designers de interiores, a partir de R$ 48,50','3 guias para arquitetos e designers de interiores')
S['complementos']=c[:x]+MOV.replace('class="mov"','class="mov mov-1"')+'\n    '+tour+kit+cat
# ---------- pranchas ----------
q=S['pranchas'];q=h2_h3(q,0);S['pranchas']=re.sub(r'<h3 class="h2" id="pr-h"','<h3 class="h2" id="pr-h"',q)
# ---------- H2 5: o que você recebe ----------
r=S['memorial'];r=h2_txt(r,'O que você recebe')
r=one(r,'<b>A solução</b> · O que é','<b>O guia</b> · O que é')
r=one(r,' Está com 50% de desconto: de R$ 97 por R$ 48,50.</p>','</p>')
r=re.sub(r'<div class="act">.*?</div>','',r,1,flags=re.S)
S['memorial']=r
r=S['metodo'];r=h2_h3(r);r=re.sub(r'<div class="row"><span class="n">(W0\d)</span><h3>(.*?)</h3>',r'<div class="row"><span class="n">\1</span><h4 class="h3">\2</h4>',r);r=one(r,'<span>O método</span>','<span>Os 7 workflows, W01 a W07</span>');S['metodo']=r
r=S['aulas'];r=h2_h3(r);r=re.sub(r'(<span class="tech">Aula.*?</span>)<h3>(.*?)</h3>',r'\1<h4 class="h3">\2</h4>',r);r=one(r,'<span>Vídeo-aulas</span>','<span>As 4 vídeo-aulas</span>');S['aulas']=r
EXTRAS='''<section class="band gut" id="materiais">
  <div class="wrap">
    <div class="mats">
      <div class="mat"><span class="tech">Pack de prompts</span><h3>60 prompts prontos</h3><p>Para imagem, briefing, proposta, obra, marketing e edição de foto. É copiar, trocar os dados do seu projeto e gerar.</p></div>
      <div class="mat"><span class="tech">7 templates</span><h3>Modelos em PDF e Word</h3><p>Arquivo-mestre, proposta, roteiro de briefing, cláusula de IA para contrato e checklists.</p></div>
      <div class="mat"><span class="tech">Planilha de ROI</span><h3>Horas e reais na ponta do lápis</h3><p>Coloque os seus números e veja quanto tempo volta para o escritório. A calculadora abaixo dá uma prévia.</p></div>
    </div>
  </div>
</section>'''
r=S['conta'];r=h2_h3(r);r=one(r,'<span>O que você economiza</span>','<span>Calculadora de ROI</span>');S['conta']=r
# ---------- H2 6: como funciona ----------
COMO=f'''<section class="band soft gut" id="como-funciona">
  <div class="wrap">
    <div class="head">
      <div class="t"><span class="eyebrow dtl"><b aria-hidden="true">00</b><span>Passo a passo</span><i aria-hidden="true">A-00</i></span><h2>Como funciona</h2></div>
      <p>Você não precisa ler tudo para começar. Abra o workflow do projeto que está na sua mesa hoje e aplique.</p>
    </div>
    <ol class="passos">
      <li><b>Compra</b><span>Pix ou cartão, na Kiwify.</span></li>
      <li><b>Acesso imediato</b><span>Com o pagamento aprovado, o acesso chega no seu e-mail.</span></li>
      <li><b>Escolha o workflow</b><span>Abra o que serve para o projeto em que você está agora.</span></li>
      <li><b>Aplique</b><span>Use os prompts prontos e revise o resultado com o seu olhar de arquiteto.</span></li>
    </ol>
    <div class="wf-cta"><a class="btn cta" href="{CK}" data-loc="como-funciona">Garantir meu acesso</a></div>
  </div>
</section>'''
S['casos']=re.sub(r'<h3>(.*?)</h3>',r'<h4 class="h3">\1</h4>',S['casos']);S['casos']=h2_h3(S['casos'])
S['rotina']=h2_h3(S['rotina'])
S['rotina'],_k=re.subn(r'\s*<figure class="ugc" data-ugc="renderista">.*?</figure>','',S['rotina'],flags=re.S);assert _k==1
for _a,_b in(('Quatro cenas','Três cenas'),('Render caro, alteração de última hora, falta de processo','Alteração de última hora, falta de processo'),('Cena 02/04','Cena 01/03'),('Cena 03/04','Cena 02/03'),('Cena 04/04','Cena 03/03')): S['rotina']=one(S['rotina'],_a,_b)
S['rotina']=one(S['rotina'],'<span class="small">','<span class="small">') if '<span class="small">' in S['rotina'] else S['rotina']
# ---------- H2 7: garantia ----------
GAR=f'''<section class="band soft gut" id="garantia">
  <div class="wrap">
    <div class="gar">
      <div class="gar-s" aria-hidden="true"><b>7</b><span>dias de garantia<br>incondicional</span></div>
      <div class="gar-t">
        <span class="eyebrow dtl"><b aria-hidden="true">00</b><span>Garantia</span><i aria-hidden="true">A-00</i></span>
        <h2>O risco é nosso</h2>
        <p class="gar-p">Você tem 7 dias para testar tudo: abrir o guia, aplicar os workflows no seu projeto atual. Se não for para você, peça o reembolso pela Kiwify e <strong>devolvemos 100% do valor.</strong> Sem burocracia e sem precisar nos convencer de nada.</p>
        <ul class="gar-l"><li>O prazo conta a partir do dia da compra.</li><li>O pedido é feito direto na página de reembolso da Kiwify.</li><li>Vale mesmo que você já tenha usado os prompts e os templates.</li></ul>
      </div>
    </div>
  </div>
</section>'''
# ---------- preço ----------
o=S['oferta'];o=h2_h3(o);o=one(o,'<span>Ficha técnica</span>','<span>Preço</span>')
o=one(o,'IA para Arquitetos · Ed. Nov 2026','IA para Arquitetos')
o=one(o,'<div class="offer">',f'''<p class="ancora">Um único render terceirizado custa de R$ 300 a R$ 500 por imagem. <b>O guia completo, com os 7 workflows, custa R$ 48,50.</b></p>
    {conta_reg('preco').replace('class="cont"','class="cont cont-g"')}
    <div class="offer">''')
o=one(o,'<a class="btn bz cta" href="#" data-loc="quadro">Garantir meu acesso</a>',f'<a class="btn bz cta" href="{CK}" data-loc="quadro">Garantir meu acesso</a>{MICRO}')
o=one(o,'<span class="k">Garantia</span><b>7 dias</b>','<span class="k">Garantia</span><b>7 dias, incondicional</b>')
a=o.index('<div class="guar">');b=o.rindex('</div>',0,o.rindex('</div>',0,o.rindex('</section>'))) ;
g=o[a:];d=0
for m in re.finditer(r'<div|</div>',g):
    d+=1 if m.group(0)=='<div' else -1
    if d==0: fimg=m.end();break
o=o[:a]+o[a+fimg:]
S['oferta']=o
# ---------- FAQ ----------
f=S['faq'];f=h2_txt(f,'Perguntas frequentes');f=one(f,'<span>Dúvidas</span>','<span>Dúvidas</span>')
f=re.sub(r'(<[^>]*>)Perguntas frequentes(</(?!h2)[^>]*>)',r'\1Sobre o guia\2',f,1)
def faq(q,novoq,resp):
    global f
    m=re.search(r'<details><summary>'+re.escape(q)+r'</summary><p>.*?</p></details>',f,re.S);assert m,q
    f=f.replace(m.group(0),f'<details><summary>{novoq}</summary><p>{resp}</p></details>')
faq('O conteúdo está atualizado?','O conteúdo está atualizado?','Sim. As ferramentas mudam, então o guia recebe atualizações, sem custo para quem já comprou.')
faq('E se eu não gostar?','Como funciona a garantia e como peço o reembolso?','A garantia é incondicional por 7 dias, contados da compra. Se o guia não for para você, faça o pedido na página de reembolso da Kiwify, com o e-mail usado na compra, ou chame a gente no WhatsApp. Devolvemos 100% do valor. No cartão, a data em que o estorno aparece depende do banco.')
faq('Como recebo o material?','O acesso é imediato depois da compra?','Sim. Assim que o pagamento é aprovado, a Kiwify manda um e-mail com o acesso à área de membros. Lá estão o e-book, os 60 prompts, os templates em PDF e Word, a planilha e as vídeo-aulas.')
faq('Serve para quem nunca usou IA?','Para quem o guia serve?','Para arquitetos e designers de interiores que já projetam, por exemplo no SketchUp, e querem ganhar tempo em render, briefing, proposta e apresentação. Não precisa ter usado IA antes: o plano de 7 dias e a Aula 1 começam do zero. O guia não ensina a projetar nem a modelar em 3D.')
m=re.search(r'<details><summary>A IA vai substituir o arquiteto\?</summary>.*?</details>',f,re.S);assert m
S['faq']=f
S['fim']=h2_p(S['fim'])
ordem=[S['inicio'],PROVA,S['problema'],S['prova'],PROP,MOOD,S['complementos'],S['pranchas'],S['memorial'],S['metodo'],S['aulas'],EXTRAS,S['conta'],COMO,S['casos'],S['rotina'],S['autor'],GAR,S['oferta'],S['faq'],S['fim']]
body='\n\n'.join(ordem)
# renumera as folhas
n=[1]
def num(m):
    n[0]+=1;v=f'{n[0]:02d}'
    return re.sub(r'(<b aria-hidden="true">)\d\d(</b>)',rf'\g<1>{v}\2',re.sub(r'A-\d\d',f'A-{v}',m.group(0)))
body=re.sub(r'<span class="eyebrow dtl"><b aria-hidden="true">\d\d</b>.*?</i></span>',num,body,flags=re.S)
body=body.replace('<b>01 / 14</b>',f'<b>01 / {n[0]:02d}</b>')
t=t[:m0]+'<main id="conteudo">\n'+body+'\n'+t[m1:]
t=t.replace('IA para Arquitetos · Marmer Butik · Edição Novembro 2026','IA para Arquitetos · Marmer Butik')
t=re.sub(r'(<a class="[^"]*\bcta\b[^"]*" )href="#"',rf'\1href="{CK}"',t)
# ---------- cabeça ----------
TIT='IA para Arquitetos — Render 3D em 15 min, proposta em 24h | Guia + prompts prontos'
DES='Inteligência artificial para arquitetos: render 3D em 15 min, 7 workflows, pack de prompts e garantia de 7 dias. De R$ 97 por R$ 48,50.'
t=re.sub(r'<title>.*?</title>',f'<title>{TIT}</title>',t,1)
t=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+DES,t,1)
for p in ('property="og:title"','name="twitter:title"'): t=re.sub(rf'(<meta {p} content=")[^"]*',lambda m:m.group(1)+TIT,t,1)
for p in ('property="og:description"','name="twitter:description"'): t=re.sub(rf'(<meta {p} content=")[^"]*',lambda m:m.group(1)+DES,t,1)
# ---------- dados estruturados ----------
m=re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)',t,re.S);g=json.loads(m.group(2))
txt=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
fa=re.search(r'<section[^>]*id="faq".*?</section>',t,re.S).group(0);qa=[(txt(a),txt(b)) for a,b in re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>',fa,re.S)]
g['@graph']=[x for x in g['@graph'] if not x.get('@id','').endswith('#ugc-renderista')]
assert 'ugc-renderista' not in json.dumps(g),'ref'
for node in g['@graph']:
    ty,idd=node.get('@type'),node.get('@id','')
    if ty=='FAQPage': node['mainEntity']=[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in qa if not a.startswith('"')]
    if ty=='WebPage': node.update(name=TIT,description=DES,dateModified='2026-12-29')
    if idd.endswith('/#product'): node['offers']['priceValidUntil']='2026-12-31'
t=t[:m.start(2)]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+t[m.end(2):]
# ---------- scripts ----------
t=one(t,"track('ia_arq_view');","window.iaTrack=track;track('ia_arq_view');\n"+open('/home/claude/lp47/cont.js',encoding='utf-8').read())
t=one(t,"const vs=document.getElementById('vsl'),","const vs=document.getElementById('compra'),")
t=one(t,'()=>track("ia_arq_whatsapp",{location:"flutuante-lp"})','()=>window.iaTrack&&window.iaTrack("ia_arq_whatsapp",{location:"flutuante-lp"})')
a=t.index('<main id="conteudo">');z=t.index('</main>');t=t[:a]+re.sub(r'R\$ (?=\d)','R$\u00a0',t[a:z])+t[z:]
open('/home/claude/lp47/site/index.html','w',encoding='utf-8').write(t)
import datetime
P='/home/claude/lp47/site/';O='/home/claude/lp46/site/'
c=open(O+'cursos/index.html',encoding='utf-8').read();open(P+'cursos/index.html','w',encoding='utf-8').write(one(c,'Guia prático · Edição Novembro 2026','Guia prático'))
for a in('llms.txt','llms-full.txt'):
    c=open(O+a,encoding='utf-8').read()
    c=c.replace(' Edição Novembro 2026.','').replace('Sim, Edição Novembro 2026. Atualizações futuras são gratuitas.','Sim. As ferramentas mudam, então o guia recebe atualizações, sem custo para quem já comprou.').replace('Sim, Atualizações','Sim. Atualizações')
    c=c.replace('Última atualização: 28/12/2026','Última atualização: 29/12/2026').replace('- Garantia: 7 dias, reembolso de 100% pela Kiwify.','- Garantia: incondicional de 7 dias, contados da compra. O pedido é feito na página de reembolso da Kiwify e o valor devolvido é de 100%.')
    if a=='llms-full.txt' and '## ' in c:
        i=c.index('## Perguntas frequentes');k=c.index('## Empresa',i)
        c=c[:i]+'## Perguntas frequentes\n\n'+''.join(f'### {q}\n\n{v}\n\n' for q,v in qa if not q.startswith('"'))+c[k:]
        c=one(c,'7 dias, reembolso de 100% pela Kiwify, sem perguntas.','Incondicional, de 7 dias contados da compra. O pedido é feito na página de reembolso da Kiwify e o valor devolvido é de 100%.')
    assert 'Edição Nov' not in c;open(P+a,'w',encoding='utf-8').write(c)
c=open(O+'sitemap.xml',encoding='utf-8').read()
for u in('','cursos/'): c=re.sub(rf'(<loc>https://iaparaarquitetos\.com\.br/{u}</loc>\s*<lastmod>)[^<]*',r'\g<1>2026-12-29',c)
c,_k=re.subn(r'\s*<video:video>(?:(?!</video:video>).)*ugc-oferta-renderista.*?</video:video>','',c,flags=re.S);assert _k==1
open(P+'sitemap.xml','w',encoding='utf-8').write(c)
print('folhas',n[0],'faq',len(qa),len(t))
for m in re.finditer(r'<(h[1-4])[^>]*>(.*?)</\1>',re.sub(r'<template.*?</template>','',t,flags=re.S),re.S):
    if m.group(1) in('h1','h2'):print(m.group(1),txt(m.group(2)))
print('edicao:',len(re.findall('Edição Nov|Ed\\. Nov',t)),'cta',len(re.findall(r'class="[^"]*\bcta\b',t)),'href#',len(re.findall(r'href="#"',t)))
