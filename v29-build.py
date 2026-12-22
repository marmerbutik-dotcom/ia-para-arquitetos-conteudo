import re,json,shutil,subprocess
S='/home/claude/lp29/site'; U='/home/claude/ugc4'
vids=[('renderista','Render: R$ 1.500 a imagem','Uma arquiteta conta que pagou R$ 1.500 por uma imagem de render 3D e que o guia inteiro, com passo a passo, sai por R$ 48,50.'),
      ('sexta','Alteração de sexta','Sexta, seis da tarde, o cliente pede outra versão para amanhã: antes era pânico, hoje a nova versão sai em 15 minutos.'),
      ('processo','Não é talento, é processo','A colega que entrega tudo rápido não é mais talentosa: ela só tem o processo. O guia está pela metade do preço.'),
      ('manual','Não é curso, é manual','IA não é curso de tecnologia complicado: o guia é um manual de processos com prompt pronto, por R$ 48,50.')]
for k,(slug,_,_) in enumerate(vids,1):
    shutil.copy(f'{U}/lp{k}.mp4',f'{S}/media/ugc-oferta-{slug}.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-ss','0.8','-i',f'{U}/lp{k}.mp4','-frames:v','1','-vf','scale=540:960','-q:v','5',f'{S}/img/ugc-oferta-{slug}.jpg'],check=True)
t=open(f'{S}/index.html').read()
# renumber 12->13, 11->12, 10->11
for a,b in [('12','13'),('11','12'),('10','11')]:
    t=t.replace(f'<b aria-hidden="true">{a}</b>',f'<b aria-hidden="true">{b}</b>').replace(f'<i aria-hidden="true">A-{a}</i>',f'<i aria-hidden="true">A-{b}</i>')
play='<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M7 5v14l12-7z" fill="currentColor"/></svg>'
cards=''
for k,(slug,tit,desc) in enumerate(vids,1):
    cards+=f'''      <figure class="ugc" data-ugc="{slug}">
        <div class="fr"><video playsinline webkit-playsinline preload="none" controlslist="nodownload" poster="img/ugc-oferta-{slug}.jpg" width="720" height="1280" aria-label="Vídeo de 10 segundos, dramatização com apresentadora criada com IA: {desc}"><source src="media/ugc-oferta-{slug}.mp4" type="video/mp4"></video>
        <button class="pl" type="button" aria-label="Assistir com som: {tit}"><span>{play}Assistir · 0:10</span></button></div>
        <figcaption><b>{tit}</b><span>Cena {k:02d}/04</span></figcaption>
      </figure>
'''
sec=f'''<!-- na rotina (UGC da oferta) -->
<section class="band soft gut" id="rotina">
  <div class="wrap">
    <div class="head">
      <div class="t"><span class="eyebrow dtl"><b aria-hidden="true">10</b><span>Na rotina</span><i aria-hidden="true">A-10</i></span><h2>Quatro cenas que todo escritório conhece, <em>em 10 segundos cada.</em></h2></div>
      <p>Render caro, alteração de última hora, falta de processo e medo de tecnologia. Toque em um vídeo para ouvir com som.</p>
    </div>
    <div class="ugcs">
{cards}    </div>
    <div class="rot-cta">
      <a class="btn cta" href="#" data-loc="rotina">Quero o guia por R$ 48,50</a>
      <span class="small">de <s>R$ 97</s> por R$ 48,50 · ou 12x de R$ 5,02 · garantia de 7 dias</span>
    </div>
    <p class="rot-ia">Dramatizações com apresentadoras criadas com IA. Elas não são clientes e não relatam resultados pessoais.</p>
  </div>
</section>

'''
anchor='<!-- oferta -->'; assert t.count(anchor)==1
t=t.replace(anchor,sec+anchor)
css='''
/* ---------- v29: na rotina (4 UGCs da oferta) ---------- */
#rotina .ugcs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(14px,2vw,24px)}
.ugc{margin:0;display:flex;flex-direction:column;gap:12px;min-width:0}
.ugc .fr{position:relative;aspect-ratio:9/16;border:1px solid var(--line);background:var(--card);overflow:hidden}
.ugc video{width:100%;height:100%;object-fit:cover;display:block;background:var(--soft)}
.ugc .pl{position:absolute;inset:0;width:100%;display:flex;align-items:flex-end;justify-content:center;padding:0 0 16px;margin:0;border:0;border-radius:0;background:linear-gradient(180deg,rgba(20,18,16,0) 62%,rgba(20,18,16,.42));cursor:pointer}
.ugc .pl span{display:inline-flex;align-items:center;gap:8px;background:rgba(250,247,242,.95);color:#1F1D1A;font:500 .68rem/1 var(--f-tech);letter-spacing:.12em;text-transform:uppercase;padding:11px 14px}
.ugc .pl:focus-visible span{outline:2px solid var(--bronze);outline-offset:3px}
.ugc.on .pl{display:none}
.ugc figcaption{display:flex;justify-content:space-between;align-items:baseline;gap:10px;font-family:var(--f-tech);font-size:.66rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.ugc figcaption b{font-family:var(--f-body);font-size:.86rem;letter-spacing:0;text-transform:none;font-weight:600;color:var(--ink)}
.ugc figcaption span{white-space:nowrap}
.rot-cta{display:flex;flex-wrap:wrap;align-items:center;gap:12px 24px;margin-top:clamp(28px,4vw,44px)}
.rot-ia{margin-top:14px;font-size:.84rem;color:var(--muted);max-width:66ch}
@media (max-width:1000px){#rotina .ugcs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:620px){#rotina .ugcs{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin-right:-16px;padding-right:16px;scrollbar-width:none;-webkit-overflow-scrolling:touch}#rotina .ugcs::-webkit-scrollbar{display:none}.ugc{flex:0 0 74%;scroll-snap-align:start}.rot-cta{flex-direction:column;align-items:stretch;text-align:center}.rot-cta .btn{justify-content:center}}
'''
i=t.find('</style>'); t=t[:i]+css+t[i:]
js='''
/* ---------- v29: na rotina — um vídeo por vez, com som ---------- */
(function(){const cs=[...document.querySelectorAll('.ugc')];if(!cs.length)return;
cs.forEach(c=>{const v=c.querySelector('video'),b=c.querySelector('.pl');const q={};
b.addEventListener('click',()=>{cs.forEach(o=>{if(o!==c){const ov=o.querySelector('video');ov.pause()}});c.classList.add('on');v.controls=true;v.muted=false;try{v.currentTime=0}catch(e){}const p=v.play();if(p&&p.catch)p.catch(()=>{});track('ia_arq_video',{ugc:c.dataset.ugc,acao:'play'})});
v.addEventListener('play',()=>cs.forEach(o=>{if(o!==c)o.querySelector('video').pause()}));
v.addEventListener('ended',()=>{if(!q.e){q.e=1;track('ia_arq_video',{ugc:c.dataset.ugc,acao:'fim'})}})})})();
'''
anchor2='/* ---------- VSL:'; assert t.count(anchor2)==1
t=t.replace(anchor2,js+anchor2)
# schema
m=re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)',t,re.S); d=json.loads(m.group(2))
for slug,tit,desc in vids:
    d['@graph'].append({"@type":"VideoObject","@id":f"https://iaparaarquitetos.com.br/#ugc-{slug}","name":f"{tit} · IA para Arquitetos","description":f"Dramatização com apresentadora criada com IA. {desc}","thumbnailUrl":f"https://iaparaarquitetos.com.br/img/ugc-oferta-{slug}.jpg","contentUrl":f"https://iaparaarquitetos.com.br/media/ugc-oferta-{slug}.mp4","uploadDate":"2026-12-22","duration":"PT10S","inLanguage":"pt-BR","publisher":{"@id":"https://www.marmerbutik.com/#organization"}})
for n in d['@graph']:
    if n.get('@type')=='WebPage': n['dateModified']='2026-12-22'
js_ld=json.dumps(d,ensure_ascii=False,separators=(',',':'))
t=t[:m.start(2)]+js_ld+t[m.end(2):]
open(f'{S}/index.html','w').write(t)
# sitemap
sm=open(f'{S}/sitemap.xml').read()
add=''.join(f'<video:video><video:thumbnail_loc>https://iaparaarquitetos.com.br/img/ugc-oferta-{s}.jpg</video:thumbnail_loc><video:title>{ti} · IA para Arquitetos</video:title><video:description>Dramatização com apresentadora criada com IA. {de}</video:description><video:content_loc>https://iaparaarquitetos.com.br/media/ugc-oferta-{s}.mp4</video:content_loc><video:duration>10</video:duration><video:publication_date>2026-12-22</video:publication_date></video:video>\n    ' for s,ti,de in vids)
i=sm.find('<video:video>'); sm=sm[:i]+add+sm[i:]
sm=re.sub(r'<lastmod>[^<]*</lastmod>','<lastmod>2026-12-22</lastmod>',sm,count=1)
open(f'{S}/sitemap.xml','w').write(sm)
print('ok',len(t))
