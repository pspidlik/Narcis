import subprocess,os
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H)
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet"><style>body{margin:0}*{box-sizing:border-box}</style>'
INK='#1f1c1a';RED='#a51c29'
LOGO='/home/user/Narcis/brand/logo/png/logo-na-vysku-mono-cerna.png'
LAB="font-size:24px;font-weight:800;letter-spacing:.24em"
cal=f'<svg width="40" height="40" viewBox="0 0 40 40" fill="none" stroke="{INK}" stroke-width="3.5"><rect x="4" y="7" width="32" height="29" rx="6"/><path d="M4 16h32M13 3v8M27 3v8" stroke-linecap="round"/></svg>'
def row(dn,num,txt,on=True):
    if on:
        chip=f'<div style="background:#e6d0b1;color:{INK};font-size:28px;font-weight:700;border-radius:999px;padding:12px 26px">Volné termíny</div>'
        return f'''<div style="display:flex;align-items:center;gap:34px;padding:20px 0;border-top:2px solid {INK}12">
<div style="width:110px;text-align:center"><div style="font-size:64px;font-weight:800;line-height:1;letter-spacing:-.03em">{num}</div></div>
<div style="flex:1;font-size:38px;font-weight:700">{txt}</div>{chip}</div>'''
    return f'''<div style="display:flex;align-items:center;gap:34px;padding:20px 0;border-top:2px solid {INK}12;opacity:.35">
<div style="width:110px;text-align:center"><div style="font-size:64px;font-weight:800;line-height:1;letter-spacing:-.03em">{num}</div></div>
<div style="flex:1;font-size:38px;font-weight:700">{txt}</div></div>'''
card=f'''<div style="background:#fbf8f3;border-radius:48px;box-shadow:0 18px 50px #1f1c1a1f;padding:40px 56px 26px">
<div style="display:flex;align-items:center;gap:20px;padding-bottom:20px">{cal}<div style="font-size:34px;font-weight:800;flex:1">Prosinec</div></div>
{row("PO","28","Pondělí")}{row("ÚT","29","Úterý")}{row("ST","30","Středa")}{row("ČT","31","Silvestr",False)}</div>'''
def page(w,h,inner): return f'<!doctype html><meta charset="utf-8">{F}<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:#f3ece2;color:{INK};font-family:\'Schibsted Grotesk\'">{inner}</div>'
head=lambda top:f'''<div style="position:absolute;top:{top}px;left:0;right:0;text-align:center">
<div style="{LAB};opacity:.55">MEZI SVÁTKY STŘÍHÁM</div>
<div style="margin-top:26px;font-family:'Instrument Serif';font-style:italic;font-size:132px;line-height:.98">Na Silvestra<br><span style="color:{RED}">čerstvě ostříhaný</span></div></div>'''
P={}
P['post']=(1080,1350,head(96)+f'''<div style="position:absolute;top:470px;left:110px;right:110px">{card}</div>
<div style="position:absolute;top:1100px;left:0;right:0;text-align:center"><div style="font-size:38px;font-weight:700">Napiš mi do DM nebo zavolej</div><div style="margin-top:10px;font-size:38px;font-weight:800;color:{RED}">777 787 147</div></div>''')
P['story']=(1080,1920,head(250)+f'''<div style="position:absolute;top:660px;left:90px;right:90px">{card}</div>
<div style="position:absolute;top:1270px;left:0;right:0;text-align:center;font-size:40px;font-weight:700">Napiš mi do DM</div>
<div style="position:absolute;top:1640px;left:0;right:0;text-align:center"><div style="font-size:30px;font-weight:600;opacity:.6">Pánský střih 179 Kč</div><div style="margin-top:8px;font-size:30px;font-weight:600;opacity:.6">Vlassalon, Prostějov</div></div>''')
for n,(w,h,b) in P.items():
    p=f'{H}/{n}.html';open(p,'w').write(page(w,h,b))
    subprocess.run(['node',f'{H}/shot.js',p,f'{OUT}/{ {'post':'1-NE-27-12-post-mezi-svatky','story':'2-NE-27-12-story-mezi-svatky'}[n] }.png',str(w),str(h)],check=True)
