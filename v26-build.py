import re
p='site/index.html'; s=open(p).read()

# 1) fontes: Archivo (títulos e texto) + IBM Plex Mono (anotações)
old_font=re.search(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2\?[^"]+">',s).group(0)
s=s.replace(old_font,'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@300..600&family=IBM+Plex+Mono:wght@400;500&display=swap">')

casos = """<!-- casos de uso (ilustrativos) -->
<section class="band blue gut" id="casos">
  <div class="wrap">
    <div class="head">
      <div class="t"><span class="eyebrow">Exemplos de uso</span><h2>Três semanas comuns de escritório, <em>com o guia aberto.</em></h2></div>
      <p>Cenários ilustrativos montados com os workflows do guia, para você ver onde cada um entra na sua rotina. Não são depoimentos: os relatos das arquitetas que estão testando o guia entram aqui assim que chegarem.</p>
    </div>
    <div class="casos">
      <article class="caso">
        <header class="tech"><span>Caso 01 / 03</span><span>W04 · W05</span></header>
        <h3>Casa de praia, primeira reunião.</h3>
        <p class="sit">O cliente mandou fotos do terreno e duas referências do Pinterest. Quer ver uma direção antes de fechar o contrato.</p>
        <ol>
          <li>Na reunião, o roteiro do W04 vira programa de necessidades e três direções de conceito.</li>
          <li>No dia seguinte, o arquivo-mestre do W05 monta a proposta com o conceito escolhido.</li>
          <li>O follow-up já está escrito para mandar em 48 horas.</li>
        </ol>
        <footer class="tech"><span>Estimativa do guia</span><b>briefing 1 h · proposta 24 h</b></footer>
      </article>
      <article class="caso">
        <header class="tech"><span>Caso 02 / 03</span><span>W01 · W02</span></header>
        <h3>Apartamento de 90 m², apresentação na sexta.</h3>
        <p class="sit">O modelo do SketchUp está pronto, mas não sobrou orçamento nem prazo para render terceirizado.</p>
        <ol>
          <li>O W01 transforma o modelo branco em render de apresentação, mantendo geometria e câmera.</li>
          <li>Com o W02, a poltrona e a luminária especificadas aparecem em cena de revista, em três variações.</li>
          <li>O checklist de revisão confere proporção, materiais e luz antes de enviar.</li>
        </ol>
        <footer class="tech"><span>Estimativa do guia</span><b>render de ~4 h para ~15 min</b></footer>
      </article>
      <article class="caso">
        <header class="tech"><span>Caso 03 / 03</span><span>W06 · W07</span></header>
        <h3>Escritório de duas pessoas, Instagram parado.</h3>
        <p class="sit">O perfil não é atualizado há meses e a obra em andamento pede ata, memorial e cronograma toda semana.</p>
        <ol>
          <li>As imagens aprovadas viram as 12 pautas e as legendas da rotina do W06.</li>
          <li>Os prompts do W07 escrevem atas e memoriais a partir das suas anotações.</li>
          <li>No fim da obra, o manual do morador sai do mesmo material.</li>
        </ol>
        <footer class="tech"><span>Estimativa do guia</span><b>Instagram em 2 h por semana</b></footer>
      </article>
    </div>
    <p class="casos-nota tech">Cenários ilustrativos · os tempos são estimativas dos workflows do guia · o projeto, a revisão e a assinatura continuam com você</p>
  </div>
</section>

"""
s=s.replace('<!-- aulas -->', casos+'<!-- aulas -->', 1)

# 2) títulos de desenho no lugar dos "eyebrows"
n=[0]
def dt(m):
    n[0]+=1; k=n[0]
    return f'<span class="eyebrow dtl"><b aria-hidden="true">{k:02d}</b><span>{m.group(1)}</span><i aria-hidden="true">A-{k:02d}</i></span>'
s=re.sub(r'<span class="eyebrow">([^<]+)</span>',dt,s)

# 3) eixos e carimbo na abertura
s=s.replace('<section class="band gut" id="inicio" aria-labelledby="h1">','<section class="band gut" id="inicio" aria-labelledby="h1">\n  <div class="eixos" aria-hidden="true"><span>A</span><span>B</span><span>C</span><span>D</span><span>E</span></div>',1)
carimbo='''    <div class="selo tech" aria-hidden="true">
      <div><span>Projeto</span><b>IA para Arquitetos</b></div>
      <div><span>Conteúdo</span><b>7 workflows · 60 prompts · 4 aulas</b></div>
      <div><span>Autoria</span><b>Marmer Butik</b></div>
      <div><span>Folha</span><b>01 / 12</b></div>
      <div><span>Data</span><b>Dez 2026</b></div>
      <div><span>Rev.</span><b>24</b></div>
    </div>
'''
i=s.index('<!-- problema -->'); j=s.rindex('</section>',0,i); k=s.rindex('  </div>\n',0,j)
s=s[:k]+carimbo+s[k:]

CSS=r'''
/* =====================================================================
   v24 · linguagem de prancha de arquitetura
   papel de desenho, grafite, uma cor de revisão; tipografia de escritório
   (Archivo + Plex Mono), títulos de desenho numerados, eixos, cotas, carimbo
   ===================================================================== */
:root{
  --osso:#F3F2EE; --card:#FBFBF9; --ink:#171716; --muted:#5F5D58; --soft:#EAE8E2;
  --bronze:#B0482A; --line:#D7D4CC; --grid:rgba(23,23,22,.035); --gridB:rgba(23,23,22,.07);
  --f-disp:"Jost", "Futura", "Century Gothic", "Helvetica Neue", Arial, sans-serif;
  --f-body:"Jost", "Futura", "Century Gothic", "Helvetica Neue", Arial, sans-serif;
  --f-tech:"IBM Plex Mono", ui-monospace, Menlo, Consolas, monospace;
  --hair:rgba(23,23,22,.22);
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --osso:#121211; --card:#1A1A18; --ink:#ECEBE6; --muted:#9C9992; --soft:#171715;
  --bronze:#E0734F; --line:#2D2C29; --grid:rgba(236,235,230,.03); --gridB:rgba(236,235,230,.06); --hair:rgba(236,235,230,.22)}}
:root[data-theme="dark"]{
  --osso:#121211; --card:#1A1A18; --ink:#ECEBE6; --muted:#9C9992; --soft:#171715;
  --bronze:#E0734F; --line:#2D2C29; --grid:rgba(236,235,230,.03); --gridB:rgba(236,235,230,.06); --hair:rgba(236,235,230,.22)}

body{font-weight:400;font-size:17px;line-height:1.62}
h1,h2,h3{font-family:var(--f-disp);font-weight:400;letter-spacing:-.02em;line-height:1.05}
h1 em,h2 em,h3 em,.verdict em,.card h1 em,.card h2 em,.head h2 em,.memo h2 em,#pranchas .card h2 em,#vsl .vsl-t h2 em,.mov-t h3 em{font-style:normal;color:var(--muted);font-weight:400}
strong,b{font-weight:500}

/* papel quadriculado fino, como folha milimetrada */
.blue{background-color:var(--osso);background-image:linear-gradient(var(--gridB) 1px,transparent 1px),linear-gradient(90deg,var(--gridB) 1px,transparent 1px),linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:80px 80px,80px 80px,16px 16px,16px 16px}
.soft{background:var(--soft)}
.band{position:relative;border-top:1px solid var(--line)}
#inicio.band{border-top:0}
/* marcas de registro nos cantos de cada folha */
.band > .wrap::before,.band > .wrap::after{content:"";position:absolute;top:calc(-1 * clamp(34px,6vw,72px));width:14px;height:14px;pointer-events:none;border-color:var(--hair);border-style:solid;border-width:0}
.band > .wrap::before{left:-1px;border-left-width:1px;border-top-width:1px}
.band > .wrap::after{right:-1px;border-right-width:1px;border-top-width:1px}
#inicio > .wrap::before,#inicio > .wrap::after,#fim > .wrap::before,#fim > .wrap::after{display:none}

/* título de desenho: bolha numerada, nome sublinhado, código da folha */
.eyebrow{font-family:var(--f-tech);font-size:.7rem;font-weight:500;letter-spacing:.14em;color:var(--ink)}
.dtl{display:inline-flex;align-items:center;gap:12px;max-width:100%}
.dtl b{flex:0 0 auto;display:inline-grid;place-items:center;width:34px;height:34px;border:1px solid var(--ink);border-radius:50%;font-weight:500;font-size:.68rem;letter-spacing:.04em;color:var(--ink)}
.dtl span{padding-bottom:4px;border-bottom:1.5px solid var(--ink);line-height:1.2}
.dtl i{font-style:normal;color:var(--bronze);font-size:.64rem;letter-spacing:.1em;white-space:nowrap}
.card h1 .eyebrow.dtl,#inicio h1 .dtl{display:flex;margin-bottom:26px}
#autor .dtl{margin-bottom:6px}
.ref.tech b{color:var(--ink)}

/* botões: retângulo de grafite, rótulo técnico, seta */
.btn{border-radius:0;font-family:var(--f-tech);font-weight:500;font-size:.74rem;letter-spacing:.12em}
.btn::after{content:"→";font-family:var(--f-body);letter-spacing:0;font-size:1rem;line-height:1;transition:transform .25s}
.btn:hover::after{transform:translateX(4px)}
.btn.bz{background:var(--bronze);border-color:var(--bronze)}
.btn.bz:hover{color:var(--bronze)}

/* abertura: eixos estruturais tracejados (traço-ponto) */
#inicio{overflow:hidden}
.eixos{position:absolute;inset:0 0 auto 0;height:100%;pointer-events:none;display:grid;grid-template-columns:repeat(5,1fr);max-width:1160px;margin:0 auto;left:0;right:0}
.eixos span{position:relative;font-family:var(--f-tech);font-size:.62rem;color:var(--muted);opacity:.85}
.eixos span::before{content:"";position:absolute;left:0;top:30px;bottom:0;width:1px;background:repeating-linear-gradient(180deg,var(--hair) 0 14px,transparent 14px 18px,var(--hair) 18px 20px,transparent 20px 24px);opacity:.55}
.eixos span{display:block;padding-top:8px;text-indent:-4px;line-height:1}
.eixos span:first-child::before{display:none}
.eixos{display:none}
@media (min-width:1100px){.eixos{display:grid}}
#inicio .wrap{position:relative;z-index:1}
#inicio .hero h1 em{font-style:normal;color:var(--muted);font-weight:400}
#inicio h1{font-size:clamp(2.7rem,5.4vw,4.8rem);letter-spacing:-.025em}
#inicio .lead{font-size:1.06rem;max-width:46ch}
#inicio .lead strong{font-weight:600}

/* ganhos como quadro de áreas com cotas */
#inicio .ganho{gap:0;border:1px solid var(--ink);background:var(--card)}
#inicio .ganho li{border:0 !important;border-radius:0 !important;background:transparent !important;box-shadow:none !important;padding:14px 16px !important;position:relative}
#inicio .ganho li:nth-child(odd){border-right:1px solid var(--hair) !important}
#inicio .ganho li:nth-child(-n+2){border-bottom:1px solid var(--hair) !important}
#inicio .ganho .k{color:var(--muted)}
#inicio .ganho s{font-family:var(--f-tech);font-size:.8rem;color:var(--muted)}
#inicio .ganho b{font-family:var(--f-disp);font-weight:400;font-size:1.35rem;letter-spacing:-.02em;color:var(--ink)}
#inicio .ganho b::before{content:"";display:inline-block;width:22px;height:7px;margin:0 8px 2px 0;border-left:1px solid var(--bronze);border-right:1px solid var(--bronze);background:linear-gradient(var(--bronze),var(--bronze)) 0 50%/100% 1px no-repeat}
#inicio .assist{color:var(--muted)}
#inicio .assist::before{background:var(--bronze)}

/* vídeo da abertura com cota vertical */
#inicio .vsl-v{position:relative}
#inicio .vsl-f{border:1px solid var(--ink)}
@media (min-width:861px){
  #inicio .vsl-v::before{content:"";position:absolute;left:-20px;top:0;width:9px;height:0;padding-bottom:177.78%;border-top:1px solid var(--muted);border-bottom:1px solid var(--muted);background:linear-gradient(var(--muted),var(--muted)) 50% 0/1px 100% no-repeat}
  #inicio .vsl-v::after{content:"9 : 16";position:absolute;left:-30px;top:0;height:0;padding-bottom:177.78%;writing-mode:vertical-rl;transform:rotate(180deg);font-family:var(--f-tech);font-size:.6rem;letter-spacing:.16em;color:var(--muted);display:flex;align-items:center;justify-content:center;width:auto}
}
#vsl .vsl-play .l{border-radius:0}
#inicio .btn{white-space:nowrap;letter-spacing:.08em;padding-left:18px;padding-right:18px}

/* carimbo da folha (canto inferior da prancha) */
.selo{margin-top:clamp(36px,5vw,56px);display:grid;grid-template-columns:1.3fr 2fr 1.2fr .8fr .8fr .5fr;border:1px solid var(--ink);background:var(--card);color:var(--ink)}
.selo > div{display:flex;flex-direction:column;gap:4px;padding:10px 14px;border-right:1px solid var(--hair);min-width:0}
.selo > div:last-child{border-right:0}
.selo span{color:var(--muted);font-size:.58rem;letter-spacing:.14em}
.selo b{font-weight:500;font-size:.72rem;letter-spacing:.06em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media (max-width:860px){.selo{grid-template-columns:1fr 1fr;gap:1px;background:var(--hair)}.selo > div{border-right:0;background:var(--card)}.selo > div:nth-child(2),.selo > div:nth-child(6){display:none}}

/* listas e tabelas como legenda de prancha */
.pain ul{border-top:1px solid var(--ink)}
.pain li .tech{color:var(--bronze)}
.verdict::before{background:var(--ink);height:1px}
.verdict p{font-weight:400;letter-spacing:-.02em}

/* cartões = pranchas: cantos retos, linha de grafite */
#pranchas .card,.offer,.qa,.calc .out,.calc > div:last-child{border-radius:0 !important;box-shadow:none !important}
#pranchas .card{border:1px solid var(--hair);background:var(--card)}
#pranchas .card h2{letter-spacing:-.025em}
.offer{border-color:var(--ink)}
.aula .th{border:1px solid var(--hair)}
.aula .th::after{border-radius:0}
.aula h3{font-size:1.2rem;letter-spacing:-.015em}

/* autor: citação em grotesca leve, não em serifa */
#autor blockquote p{font-family:var(--f-disp);font-weight:300;letter-spacing:-.02em;line-height:1.3}
.faq summary,.faq h3{font-family:var(--f-disp);letter-spacing:-.015em}
.end h2{letter-spacing:-.025em}

/* exemplos de uso (cenários ilustrativos) */
.casos{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid var(--ink);background:var(--card);margin-top:clamp(28px,4vw,44px)}
.caso{display:flex;flex-direction:column;padding:22px 22px 0;border-right:1px solid var(--hair);min-width:0}
.caso:last-child{border-right:0}
.caso header{display:flex;justify-content:space-between;gap:12px;font-size:.62rem;letter-spacing:.14em;color:var(--muted);padding-bottom:12px;border-bottom:1px solid var(--hair)}
.caso header span:last-child{color:var(--bronze)}
.caso h3{font-size:1.35rem;margin:18px 0 10px;letter-spacing:-.015em}
.caso .sit{color:var(--muted);font-size:.96rem;margin:0 0 14px}
.caso ol{margin:0 0 18px;padding:0;list-style:none;counter-reset:p}
.caso li{counter-increment:p;position:relative;padding:9px 0 9px 34px;border-top:1px dashed var(--hair);font-size:.95rem;line-height:1.5}
.caso li::before{content:counter(p,decimal-leading-zero);position:absolute;left:0;top:10px;font-family:var(--f-tech);font-size:.66rem;color:var(--bronze);letter-spacing:.08em}
.caso footer{margin-top:auto;display:flex;flex-direction:column;gap:4px;padding:12px 0 16px;border-top:1px solid var(--ink)}
.caso footer span{font-size:.58rem;letter-spacing:.14em;color:var(--muted)}
.caso footer b{font-weight:500;font-size:.74rem;letter-spacing:.06em}
.casos-nota{margin-top:14px;font-size:.6rem;letter-spacing:.12em;color:var(--muted)}
@media (max-width:860px){.casos{grid-template-columns:1fr}.caso{border-right:0;border-bottom:1px solid var(--hair)}.caso:last-child{border-bottom:0}}
'''
i=s.rindex('</style>')
s=s[:i]+CSS+s[i:]
open(p,'w').write(s)
print('eyebrows',n[0])
