import numpy as np,subprocess,cv2
from PIL import Image
W,H=720,1280;M='/home/claude/lp47/site/media/ugc-oferta-'
def rd(f,*a):
    r=subprocess.run(['ffmpeg','-v','error',*a,'-i',f,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
def runs(f,y0,y1,gap=7):
    col=(f[y0:y1].mean(2)<150).any(0);rs=[];x=0
    while x<W:
        if col[x]:
            s=x
            while x<W and col[x]:x+=1
            rs.append([s,x])
        x+=1
    m=[rs[0]]
    for a,b in rs[1:]:
        if a-m[-1][1]<gap:m[-1][1]=b
        else:m.append([a,b])
    return m
# faixa (linha IA PARA ARQUITETOS), faixa do preço, fim do áudio
C={'sexta':((725,765),(785,825),9.9),'processo':((712,748),(758,798),7.15),'manual':((716,752),(762,800),6.72)}
for n,(l1,l2,ta) in C.items():
    v=rd(M+n+'.mp4');last=v[-1].copy();c=last.copy();h=l2[1]-l1[0]
    src=last[l1[0]:l1[1]].astype(np.float32)
    rs=runs(last,*l1,gap=4);print(n,rs)
    rs={'sexta':rs[1:-1],'processo':rs[:-1],'manual':[r for r in rs if r[1]<446]}[n];big=[rs[0][0],rs[-1][1]]
    # textura: suaviza a tinta e devolve o grão de uma faixa limpa
    a,b=l1[0],l2[1]
    g=last[a:b].mean(2);mk=cv2.dilate((g<np.percentile(g,60)-(26 if n=="manual" else 14)).astype(np.uint8),np.ones((9,9),np.uint8))
    bs=cv2.GaussianBlur(cv2.inpaint(last[a:b].copy(),mk,5,cv2.INPAINT_TELEA),(0,0),9).astype(np.float32)
    y=560 if n=='sexta' else None
    cand=[y0 for y0 in range(820,1230-(b-a),6) if (last[y0:y0+b-a].mean(2)<185).sum()==0];y=cand[len(cand)//2]
    t=last[y:y+b-a].astype(np.float32);t=t-cv2.GaussianBlur(t,(0,0),9)
    m=cv2.GaussianBlur(mk.astype(np.float32),(0,0),2)[...,None].clip(0,1)
    m=np.maximum(m,mk[...,None]);new=last[a:b]*(1-m)+(bs+t)*m
    # linha do nome centralizada
    x0,x1=big[0]-4,big[1]+4;w=x1-x0;nx=360-w//2;hh=l1[1]-l1[0]
    s=src[:,x0:x1];sg=s.mean(2,keepdims=True);bgv=np.percentile(sg,85);al=np.clip((bgv-6-sg)/(bgv-6-np.percentile(sg,1)),0,1)
    ink=s[sg[...,0]<np.percentile(sg,3)].mean(0)
    new[:hh,nx:nx+w]=new[:hh,nx:nx+w]*(1-al)+ink*al
    c[a:b]=new.clip(0,255).astype(np.uint8);Image.fromarray(c).save(f'card_{n}.png')
    sm=np.stack([cv2.resize(f,(90,160),interpolation=cv2.INTER_AREA) for f in v]).astype(np.float32);D=np.abs(sm-sm[-1]).mean((1,2,3))
    te=min(i for i in range(len(D)) if (D[i:]<2.5).all());ts=te-1
    while ts>0 and D[ts-1]>D[ts]*1.015:ts-=1
    ts=max(ts-1,0);print(n,'fade',ts,te,len(v))
    F=10;end=int(max(ta,te/24)*24)+(0 if n=='sexta' else 34);end=min(end,240)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-i',M+n+'.mp4','-map','0:v','-map','1:a','-af',f'afade=t=out:st={ta-.12}:d=0.12,apad','-t',str(end/24),'-c:v','libx264','-preset','slow','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','128k',f'ugc-{n}-2027.mp4'],stdin=subprocess.PIPE)
    for i in range(end):
        if i<=ts:f=v[i]
        elif i<=ts+F:k=(i-ts)/F;f=(v[ts]*(1-k)+c*k).astype(np.uint8)
        else:f=c
        p.stdin.write(f.tobytes())
    p.stdin.close();p.wait();print(n,'dur',end/24)
