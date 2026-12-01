# Builds index.html from src/board.tpl.html by embedding the images in src/img.
# Same layout as the break room board (crew-board). Run from the repo root:  python3 src/build.py
# Thank-you cards: drop photos (JPG/PNG) into src/img/thanks/ and each becomes its own slide.
import re,base64,os,json
R=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(R,'board.tpl.html')).read()
b64=lambda p,mt:f"data:{mt};base64,"+base64.b64encode(open(os.path.join(R,p),'rb').read()).decode()
M=[('LOGOT','img/logo_t.png','image/png'),('LOGO','img/logo.png','image/png'),('TIPPYO','img/tippy_o.png','image/png'),('TIPPY','img/tippy.png','image/png'),('REAR','img/rear.jpg','image/jpeg'),('FRONT','img/front.jpg','image/jpeg'),('ROLL','img/roll.jpg','image/jpeg'),('QR','img/qr.svg','image/svg+xml')]+[(f'BEST{y}',f'img/best{y}.png','image/png') for y in range(2019,2027)]
for k,p,mt in M: s=s.replace('{{'+k+'}}',b64(p,mt))
T=os.path.join(R,'img','thanks')
cards=[b64(os.path.join('img','thanks',f),'image/png' if f.lower().endswith('.png') else 'image/jpeg') for f in sorted(os.listdir(T)) if f.lower().endswith(('.jpg','.jpeg','.png'))] if os.path.isdir(T) else []
s=s.replace('/*THANKS*/[]',json.dumps(cards))
open(os.path.join(R,'..','index.html'),'w').write(s)
print(f'built index.html ({len(cards)} thank-you card{"s" if len(cards)!=1 else ""})')
