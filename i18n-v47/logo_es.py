from playwright.sync_api import sync_playwright
from PIL import Image
import base64
R='/home/claude/en-site/eng/assets/fonts-ttf/'
b=lambda f:'data:font/ttf;base64,'+base64.b64encode(open(R+f,'rb').read()).decode()
CSS=f"@font-face{{font-family:C;src:url({b('cormorant-garamond-latin-700-normal.ttf')})}}@font-face{{font-family:CI;src:url({b('cormorant-garamond-latin-600-italic.ttf')})}}@font-face{{font-family:M;src:url({b('ibm-plex-mono-latin-500-normal.ttf')})}}*{{margin:0;box-sizing:border-box}}body{{background:transparent}}"
def lock(a,i,w,h,c1,c2,c3,mono,top):
    return f"<style>{CSS}</style><div style='width:{w}px;height:{h}px;position:relative;text-align:center'><svg width='{w}' height='{h}' viewBox='0 0 480 371'><text x='190' y='256' text-anchor='end' font-family='C' font-size='396' fill='{c1}'>I</text><text x='184' y='256' font-family='CI' font-size='396' fill='{c2}'>A</text><text x='240' y='344' text-anchor='middle' font-family='M' font-size='29' letter-spacing='2.6' fill='{c1}'>PARA ARQUITECTOS</text><g stroke='{c2}' stroke-width='3'><path d='M6 357H474M6 348V366M474 348V366' fill='none'/></g></svg></div>"
def icon(n): return f"<style>{CSS}</style><div style='width:{n}px;height:{n}px;background:#1F1D1A'><svg width='{n}' height='{n}' viewBox='0 0 512 512'><text x='338' y='378' text-anchor='end' font-family='C' font-size='370' fill='#FAF7F2'>A</text><text x='330' y='378' font-family='CI' font-size='370' fill='#D8B47A'>I</text></svg></div>"
O='/home/claude/i18n/les/'
import os; os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(device_scale_factor=2)
    def s(h,w,he,n):
        g.set_viewport_size({'width':w,'height':he}); g.set_content(h); g.evaluate("document.fonts.ready"); g.wait_for_timeout(150); g.screenshot(path=O+n,omit_background=True)
    s(lock(0,0,480,371,'#1F1D1A','#A8814F',0,0,0),480,371,'logo-ai.png'); s(lock(0,0,480,371,'#FAF7F2','#EBD3A6',0,0,0),480,371,'logo-ai-light.png')
    s(icon(512),512,512,'icon.png')
i=Image.open(O+'icon.png').convert('RGB')
for n,f in((512,'icon-512.png'),(192,'icon-192.png'),(180,'apple-touch-icon.png'),(32,'favicon-32.png')): i.resize((n,n),Image.LANCZOS).save(O+f)
i.resize((256,256),Image.LANCZOS).save(O+'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
