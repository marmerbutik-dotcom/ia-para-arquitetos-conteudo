import re,os,shutil,json,html
S='/home/claude/lp47/site';P='/home/claude/lp48/site';D='2027-01-01';NB='\u00a0'
if os.path.exists(P):shutil.rmtree(P)
shutil.copytree(S,P)
for a,b in(('vsl-2027-sem-preco','vsl-arquiteta-2027'),('ugc-sexta-2027','ugc-cena-sexta'),('ugc-processo-2027','ugc-cena-processo'),('ugc-manual-2027','ugc-cena-manual')):shutil.copy(f'/home/claude/lp48/{a}.mp4',f'{P}/media/{b}.mp4')
def rd(f):return open(f'{P}/{f}',encoding='utf-8').read()
def wr(f,t):open(f'{P}/{f}','w',encoding='utf-8').write(t)
def R(t,a,b,n=1):
    a=re.escape(a).replace('\\ ','[ \u00a0]');t,k=re.subn(a,lambda m:b,t)
    assert k==n,(a[:80],k,n);return t
t=rd('index.html')
# contador: sai o HTML e o script
t,k=re.subn(r'<div class="cont" data-cont.*?</div>(?=</div>)','<span class="parc">Pix à vista ou cartão, pela Kiwify</span>',t,flags=re.S);assert k==1
t,k=re.subn(r'\s*<div class="cont cont-g" data-cont.*?</div>','',t,flags=re.S);assert k==1
a=t.index('/* v47: contador da oferta');b=t.index("/* no celular, o WhatsApp flutuante");t=t[:a]+t[b:]
# topo e quadro
t=R(t,'De <s>R$ 97</s> por <b>R$ 48,50</b>',f'<b>R${NB}97</b>')
t=R(t,'<span class="parc">ou 12x de R$ 5,02 no cartão</span>',f'<span class="parc">ou 12x de R${NB}10,03 no cartão</span>')
t=R(t,'Garantir meu acesso <b>R$ 48,50</b>','Garantir meu acesso <b>R$ 97</b>')
t=R(t,'50% off · Garantir meu acesso','Garantir meu acesso')
t=R(t,'Com a oferta de 50%, o guia sai por R$ 48,50, menos do que uma hora de render terceirizado.',f'O guia sai por R${NB}97, menos do que uma única imagem de render terceirizado.')
t=R(t,'Quero o guia por R$ 48,50',f'Quero o guia por R${NB}97')
t=R(t,'de <s>R$ 97</s> por R$ 48,50 · ou 12x de R$ 5,02 · garantia de 7 dias',f'R${NB}97 · ou 12x de R${NB}10,03 · garantia de 7 dias')
t=R(t,'custa R$ 48,50.</b>',f'custa R${NB}97.</b>')
t=R(t,'Investimento · 50% off</span><span class="de">de <s>R$ 97</s> por</span><b><sup>R$</sup>48<small>,50</small></b><span>ou 12x de R$ 5,02 no cartão','Investimento</span><b><sup>R$</sup>97</b><span>ou 12x de R$ 10,03 no cartão'.replace('R$ ','R$'+NB))
t=R(t,'Garantir meu acesso · R$ 48,50',f'Garantir meu acesso · R${NB}97')
t=R(t,'R$ 82 à vista',f'R${NB}130,50 à vista')
t=R(t,'iaOferta={valor:48.5','iaOferta={valor:97')
# FAQ (página e schema), descrições
t=R(t,'Está com 50% de desconto: de R$ 97 por R$ 48,50, com acesso',f'Custa R${NB}97, com acesso',2)
t=R(t,'Com a oferta de 50%, custa R$ 48,50 (antes R$ 97) no Pix ou em até 12x de R$ 5,02 no cartão',f'Custa R${NB}97 no Pix ou em até 12x de R${NB}10,03 no cartão',2)
t=R(t,'garantia de 7 dias. De R$ 97 por R$ 48,50.','garantia de 7 dias. R$ 97.',4)
t=R(t,'render 3D realista. De R$ 97 por R$ 48,50, com acesso imediato.','render 3D realista.')
# vídeos
t=R(t,' O guia está pela metade do preço.','',2);t=R(t,'com prompt pronto, por R$ 48,50.','com prompt pronto.',2)
t=t.replace('media/vsl-arquiteta-dez-2026.mp4','media/vsl-arquiteta-2027.mp4').replace('Vídeo de 38 segundos','Vídeo de 32 segundos').replace('"PT38S"','"PT32S"')
for n in('sexta','processo','manual'):t=t.replace(f'media/ugc-oferta-{n}.mp4',f'media/ugc-cena-{n}.mp4')
m=re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)',t,re.S);g=json.loads(m.group(2))
for x in g['@graph']:
    if x.get('@type')=='WebPage':x['dateModified']=D
    if x.get('@id','').endswith('/#product'):
        o=x['offers'];o['price']='97.00';o.pop('priceValidUntil',None);o.pop('priceSpecification')
    if x.get('@type')=='VideoObject' and re.search('vsl-arquiteta-2027|ugc-cena',x.get('contentUrl','')):
        x['uploadDate']=D
        n=re.search(r'ugc-cena-(\w+)',x['contentUrl']);
        if n and n.group(1)!='sexta':x['duration']='PT9S' if n.group(1)=='processo' else 'PT8S'
t=t[:m.start(2)]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+t[m.end(2):]
wr('index.html',t)
# outras páginas
c=rd('cursos/index.html')
c=R(c,'<b>R$ 48,50</b><s>R$ 97</s><span>50% off · 12x de R$ 5,02</span>','<b>R$ 97</b><span>12x de R$ 10,03</span>');c=R(c,'"price":"48.50"','"price":"97.00"');c=R(c,'"dateModified":"2026-12-24"',f'"dateModified":"{D}"');c=R(c,'valor:48.5','valor:97');# catálogo: campos do Search Console (descrição e política de devolução), copiados das páginas de cada produto
prod={}
for _f in('index.html','tour-animado/index.html'):
    for _m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',rd(_f),re.S):
        for _x in json.loads(_m).get('@graph',[]):
            if _x.get('@type')=='Product':prod[_x['@id']]=_x
_m=re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)',c,re.S);_g=json.loads(_m.group(2));_n=0
for _x in _g['@graph']:
    if _x.get('@type')=='ItemList':
        for _i in _x['itemListElement']:
            _p=_i['item'];_s=prod[_p['@id']];_p['description']=_s['description'];_p['offers']['hasMerchantReturnPolicy']=_s['offers']['hasMerchantReturnPolicy'];_n+=1
assert _n==3
c=c[:_m.start(2)]+json.dumps(_g,ensure_ascii=False,separators=(',',':'))+c[_m.end(2):]
wr('cursos/index.html',c)
c=rd('tour-animado/index.html');c=R(c,'R$&nbsp;48,50.','R$&nbsp;97.');wr('tour-animado/index.html',c)
c=rd('blog/index.html');c=R(c,'valor:48.5','valor:97');wr('blog/index.html',c)
for f in('render-com-ia','prompts-para-arquitetos'):
    f=f'blog/{f}/index.html';c=rd(f);c=R(c,'Custa R$&nbsp;48,50 e','Custa R$&nbsp;97 e');c=R(c,'o guia está em oferta: de R$&nbsp;97 por R$&nbsp;48,50.','conheça o guia: R$&nbsp;97, com 7 dias de garantia.');c=R(c,'valor:48.5','valor:97');wr(f,c)
for f in('llms.txt','llms-full.txt'):
    c=rd(f);c=R(c,'Oferta: 50% off, de R$ 97 por R$ 48,50 (ou 12x de R$ 5,02)','Preço: R$ 97 (ou 12x de R$ 10,03)');c=R(c,'29/12/2026','01/01/2027');c=R(c,'Vídeo de 38 segundos','Vídeo de 32 segundos')
    if f=='llms.txt':c=R(c,'R$ 48,50 com a oferta de 50% (antes R$ 97), no Pix ou em até 12x de R$ 5,02','R$ 97, no Pix ou em até 12x de R$ 10,03')
    else:
        c=R(c,'preço com a oferta de 50%: R$ 48,50 no Pix (antes R$ 97) ou em até 12x de R$ 5,02','preço do guia: R$ 97 no Pix ou em até 12x de R$ 10,03');c=R(c,'Está com 50% de desconto: de R$ 97 por R$ 48,50, com','Custa R$ 97, com');c=R(c,'Com a oferta de 50%, custa R$ 48,50 (antes R$ 97) no Pix ou em até 12x de R$ 5,02','Custa R$ 97 no Pix ou em até 12x de R$ 10,03')
    wr(f,c)
c=rd('sitemap.xml');c=R(c,' O guia está pela metade do preço.','');c=R(c,', por R$ 48,50.','.');c=c.replace('vsl-arquiteta-dez-2026.mp4','vsl-arquiteta-2027.mp4').replace('<video:duration>38<','<video:duration>32<')
for n in('sexta','processo','manual'):c=c.replace(f'media/ugc-oferta-{n}.mp4',f'media/ugc-cena-{n}.mp4')
for u in('','cursos/','tour-animado/','blog/render-com-ia/','blog/prompts-para-arquitetos/'):
    c,k=re.subn(rf'(<loc>https://iaparaarquitetos\.com\.br/{u}</loc>\s*<lastmod>)[^<]*',rf'\g<1>{D}',c);print(u,k)
wr('sitemap.xml',c)
# conferência
import glob
for f in glob.glob(P+'/**/*',recursive=True):
    if f.endswith(('.html','.txt','.xml')):
        x=open(f,encoding='utf-8').read()
        for m in re.finditer(r'48[,.]50?|5,02|50% ?(off|de)|oferta de|metade do preço|31/12|dez-2026\.mp4|2026-12-31|ugc-oferta-\w+\.mp4|data-cont',x):print('RESTA',f[len(P):],x[max(0,m.start()-60):m.end()+40].replace('\n',' '))
