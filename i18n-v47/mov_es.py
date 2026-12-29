"""Vídeos 'da planta à obra' em inglês. A imagem fica limpa; o texto vai no carimbo de prancha embaixo (nada atrás do texto sobre a imagem)."""
import sys; sys.path.insert(0,'/home/claude/en-site/eng/engine')
import evolui as E, numpy as np, subprocess, cv2
from PIL import Image,ImageDraw
W,H=1080,1920; IH=1560; OFF=130
E.zcam=lambda t:1.008+.012*np.sin(2*np.pi*t/9)
P=(250,247,242);INK=(31,29,26);BR=(154,112,62);MU=(107,100,91)
CUR=None
def et(num,nome,prompt,n): return ('e',num,nome,prompt,n)
def ti(a,b,grande=True): return ('t',a,b)
E.etiqueta=et; E.titulo=ti
cache={}
def bloco(c,rot):
    k=(c,rot)
    if k in cache: return cache[k]
    im=Image.new('RGB',(W,H-IH),P); d=ImageDraw.Draw(im)
    d.line([0,1,W,1],fill=INK,width=3); d.text((60,34),'IA PARA ARQUITECTOS',font=E.MONO(28),fill=BR); d.text((W-60,34),rot,font=E.MONO(28),fill=MU,anchor='ra')
    if c[0]=='t':
        d.text((60,92),c[1],font=E.CORM(100),fill=INK); d.text((60,200),c[2],font=E.CORMI(106),fill=BR)
    else:
        _,num,nome,pr,n=c
        d.text((60,136),num,font=E.MONO(40),fill=BR,anchor='lm'); d.text((60+72,136),nome,font=E.fnt('manrope-latin-700-normal',46),fill=INK,anchor='lm')
        if pr:
            f=E.MONO(35); ls=E.quebra('> '+pr,f,W-120); r=n+2; y=190
            for i,l in enumerate(ls):
                s=l[:max(0,r)]; d.text((60,y),s,font=f,fill=INK)
                if len(s)<len(l) or i==len(ls)-1:
                    x=60+f.getlength(s)+5; d.rectangle([x,y+6,x+16,y+42],fill=BR); break
                r-=len(l)+1; y+=52
    cache[k]=np.asarray(im); return cache[k]
def render(spec,out,poster,maxT=None):
    T,corpo,seg,imgs=E.monta(spec); T=corpo
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-preset','slow','-crf','25','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    k=0;last=None;n=int(T*30);X=15; first=None
    for i in range(n):
        t=i/30
        while k<len(seg)-1 and t>=seg[k][1]:k+=1
        f,cams=seg[k][2](t); cams=[(c,a) for c,a in cams if a>0]
        # escolhe a legenda dominante; troca seca suavizada em 8 quadros
        tit=[c for c,a in cams if c[0]=='t' and a>=.5]
        if k==0 and t<seg[0][1]-.3: tit=[('t',*spec['gancho'])]
        c=tit[0] if tit else max(cams,key=lambda z:z[1])[0] if cams else last
        if c[0]=='t' and last and last[0]=='e' and t<3: c=last
        b=bloco(c,spec['rotulo']); last=c
        out_=np.empty((H,W,3),np.uint8); out_[:IH]=f[OFF:OFF+IH]; out_[IH:]=b
        if first is None: first=out_.copy()
        if i>=n-X:
            q=(i-n+X+1)/X; out_=cv2.addWeighted(out_,1-q,first,q,0); out_[IH:]=first[IH:] if q>.5 else b
        if i==int(spec['capa']*30): Image.fromarray(out_).resize((720,1280),Image.LANCZOS).save(poster,quality=86)
        p.stdin.write(out_.tobytes())
    p.stdin.close();p.wait();print(out,round(T,2))
A='novas/estilo-apto/';C='novas/estilo-casa/'
apto=dict(gancho=("Del plano al","departamento listo"),rotulo='PLANO A OBRA',capa=6.2,frase=("El arquitecto decide.","La IA ejecuta."),etapas=[
 dict(img=A+'1-planta.jpg',nome='Plano técnico'),
 dict(img=A+'2-humanizada.jpg',nome='Plano humanizado',trans='scan',prompt='renderiza este plano: vista superior, piso de madera clara, muebles y luz natural'),
 dict(img=A+'3-obra.jpg',nome='Obra en bruto',trans='mergulho',foco=[.42,.62]),
 dict(img=A+'4-render.jpg',nome='Render final',trans='linhas',prompt='misma cámara, misma arquitectura: sala y cocina listas, luz de la tarde')])
casa=dict(gancho=("Del proyecto a la","casa lista"),rotulo='PROYECTO A CASA',capa=10.4,frase=("Muéstrales la casa","antes de construirla."),etapas=[
 dict(img=C+'1-planta.jpg',nome='Plano de la casa'),
 dict(img=C+'2-estrutura.jpg',nome='Estructura',trans='luz',prompt='a partir de este plano: casa de dos pisos, hormigón a la vista, vista aérea'),
 dict(img=C+'3-pronta.jpg',nome='Casa lista',trans='ergue',prompt='misma vista: casa terminada, madera, vidrio, piscina, hora dorada')])
import os; os.makedirs('/home/claude/i18n/mes',exist_ok=True); o='/home/claude/i18n/mes/'
w=sys.argv[1:] or ['a','c']
if 'a' in w: render(apto,o+'plan-to-apartment.mp4',o+'plan-to-apartment.jpg')
if 'c' in w: render(casa,o+'plan-to-house.mp4',o+'plan-to-house.jpg')
