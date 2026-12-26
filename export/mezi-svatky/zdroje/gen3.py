import subprocess,os,sys
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H)
# skutečná čísla doplnit 30. 12. večer:
ZAK=os.environ.get('ZAK','??');DNI=os.environ.get('DNI','??');NAVRAT=os.environ.get('NAVRAT','[datum]')
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&family=Instrument+Serif:ital@1&family=Mea+Culpa&display=swap" rel="stylesheet"><style>body{margin:0}*{box-sizing:border-box}</style>'
INK='#1f1c1a';CR='#f3ece2';RED='#a51c29'
def tile(big,lab,wide=False):
    return f'''<div style="background:#fbf8f3;border-radius:40px;padding:{'48px 48px' if wide else '40px 40px'};box-shadow:0 14px 40px #1f1c1a14;{'grid-column:1/-1;' if wide else ''}">
<div style="font-size:24px;font-weight:700;opacity:.55">{lab}</div>
<div style="margin-top:14px;font-size:{170 if wide else 104}px;font-weight:800;line-height:1;letter-spacing:-.035em">{big}</div></div>'''
def page(w,h,bg,inner,dark=False):
    if dark: base=f'background:#1a1412 url({H}/{bg}) center/cover;color:{CR}'; ov='<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,14,12,.55),rgba(20,14,12,.2) 45%,rgba(20,14,12,.6))"></div>'
    else: base=f'background:#f3ece2;color:{INK}'; ov='<div style="position:absolute;inset:0;background:radial-gradient(520px 420px at 88% 8%,#e6d0b1 0,transparent 70%),radial-gradient(460px 380px at 6% 92%,#e6d0b1 0,transparent 70%),radial-gradient(300px 260px at 92% 78%,#e9c9c4 0,transparent 70%)"></div>'
    return f'<!doctype html><meta charset="utf-8">{F}<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;{base};font-family:\'Schibsted Grotesk\'">{ov}{inner}</div>'
post=f'''<div style="position:absolute;top:96px;left:96px;right:96px">
<div style="font-size:24px;font-weight:800;letter-spacing:.24em;opacity:.55">PROSINEC V ČÍSLECH</div>
<div style="margin-top:20px;font-family:'Instrument Serif';font-style:italic;font-size:118px;line-height:1">Díky, že jste přišli</div></div>
<div style="position:absolute;top:380px;left:96px;right:96px;display:grid;grid-template-columns:1fr 1fr;gap:20px">
{tile(ZAK,'ostříhaných chlapů',True)}{tile('12. 12.','první den v křesle')}{tile(DNI,'dní stříhání')}</div>
<div style="position:absolute;bottom:96px;left:96px;right:96px;display:flex;justify-content:space-between;align-items:flex-end">
<div><div style="font-family:'Instrument Serif';font-style:italic;font-size:72px;line-height:1">PF 2027</div><div style="margin-top:12px;font-size:30px;font-weight:600;opacity:.7">Od {NAVRAT} zase stříhám</div></div>
<div style="font-family:'Mea Culpa';font-size:104px;line-height:.8;color:{RED}">Káťa</div></div>'''
story=f'''<div style="position:absolute;top:0;bottom:0;left:0;right:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<div style="font-size:24px;font-weight:800;letter-spacing:.24em;opacity:.65">BARBER BY KATE</div>
<div style="margin-top:30px;font-family:'Instrument Serif';font-style:italic;font-size:220px;line-height:.95">PF 2027</div>
<div style="margin-top:40px;font-size:40px;font-weight:600;line-height:1.45">Díky za první prosinec v křesle.<br>Od {NAVRAT} zase stříhám.</div>
<div style="margin-top:60px;font-family:'Mea Culpa';font-size:120px;line-height:.8;color:#e0525c">Káťa</div></div>'''
P={'3-ST-30-12-post-diky-za-prosinec':(1080,1350,'bg-post.png',post,False),'4-CT-31-12-story-pf-2027':(1080,1920,'bg-story.png',story,True)}
for n,(w,h,bg,b,d) in P.items():
    p=f'{H}/{n}.html';open(p,'w').write(page(w,h,bg,b,d))
    subprocess.run(['node',f'{H}/shot.js',p,f'{OUT}/{n}.png',str(w),str(h)],check=True);os.remove(p)
