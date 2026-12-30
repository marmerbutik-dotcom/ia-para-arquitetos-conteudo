/* v47: contador da oferta. Só conta e some no fim do prazo; NÃO troca preço (a volta para R$ 97 é manual) */
(function(){const F=new Date('2026-12-31T23:59:59-03:00').getTime(),C=[...document.querySelectorAll('[data-cont]')];if(!C.length)return;const z=n=>String(n).padStart(2,'0');let id=0;
function tic(){const r=F-Date.now();if(r<=0){C.forEach(c=>c.remove());clearInterval(id);return}const s=Math.floor(r/1000),v={d:Math.floor(s/86400),h:Math.floor(s/3600)%24,m:Math.floor(s/60)%60,s:s%60};
C.forEach(c=>{const n=c.querySelector('.cont-n');n.hidden=false;for(const k in v){const e=n.querySelector('[data-'+k+']'),x=z(v[k]);if(e.textContent!==x)e.textContent=x}})}
tic();id=setInterval(tic,1000)})();
/* no celular, o WhatsApp flutuante espera a primeira dobra passar para não cobrir o preço */
addEventListener('DOMContentLoaded',function(){const w=document.getElementById('wafl'),c=document.getElementById('compra');if(!w||!c||!('IntersectionObserver' in window))return;new IntersectionObserver(e=>w.classList.toggle('fora',e[0].isIntersecting||e[0].boundingClientRect.top>0)).observe(c)});
