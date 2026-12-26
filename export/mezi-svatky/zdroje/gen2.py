import subprocess,os
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.dirname(H)
F='<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet"><style>body{margin:0}*{box-sizing:border-box}</style>'
CR='#f3ece2';RED='#a51c29'
GL="background:rgba(243,236,226,.13);backdrop-filter:blur(34px) saturate(1.3);-webkit-backdrop-filter:blur(34px) saturate(1.3);border:1.5px solid rgba(243,236,226,.22);box-shadow:0 30px 80px rgba(0,0,0,.35)"
cal=f'<svg width="38" height="38" viewBox="0 0 40 40" fill="none" stroke="{CR}" stroke-width="3.5"><rect x="4" y="7" width="32" height="29" rx="6"/><path d="M4 16h32M13 3v8M27 3v8" stroke-linecap="round"/></svg>'
send=f'<svg width="38" height="38" viewBox="0 0 40 40"><path d="M5 20L35 6 27 35l-6-12z" fill="{CR}"/></svg>'
def row(num,txt,on=True):
    chip=f'<div style="background:{CR};color:#1f1c1a;font-size:27px;font-weight:700;border-radius:999px;padding:11px 26px">Volno</div>' if on else '<div style="font-size:27px;font-weight:600;opacity:.6">nestříhám</div>'
    return f'''<div style="display:flex;align-items:center;gap:32px;padding:20px 0;border-top:1.5px solid rgba(243,236,226,.16);{'' if on else 'opacity:.5'}">
<div style="width:96px;font-size:62px;font-weight:800;line-height:1;letter-spacing:-.03em">{num}</div>
<div style="flex:1;font-size:37px;font-weight:700">{txt}</div>{chip}</div>'''
card=f'''<div style="{GL};border-radius:46px;padding:34px 52px 20px">
<div style="display:flex;align-items:center;gap:18px;padding-bottom:18px">{cal}<div style="font-size:32px;font-weight:800;flex:1">Prosinec</div><div style="font-size:26px;font-weight:600;opacity:.6">Vlassalon</div></div>
{row("28","Pondělí")}{row("29","Úterý")}{row("30","Středa")}{row("31","Silvestr",False)}</div>'''
dm=f'''<div style="{GL};border-radius:999px;padding:16px 16px 16px 40px;display:flex;align-items:center;gap:20px">
<div style="flex:1;font-size:33px;font-weight:600;opacity:.75">Napiš mi do DM…</div>
<div style="width:82px;height:82px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center">{send}</div></div>'''
def head(top,size):
    return f'''<div style="position:absolute;top:{top}px;left:96px;right:96px">
<div style="font-size:24px;font-weight:800;letter-spacing:.24em;opacity:.6">MEZI SVÁTKY STŘÍHÁM</div>
<div style="margin-top:22px;font-family:'Instrument Serif';font-style:italic;font-size:{size}px;line-height:1;letter-spacing:-.01em">Na Silvestra čerstvě ostříhaný?</div></div>'''
def page(w,h,bg,inner): return f'<!doctype html><meta charset="utf-8">{F}<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;background:#1a1412 url({H}/{bg}) center/cover;color:{CR};font-family:\'Schibsted Grotesk\'"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,14,12,.7) 0%,rgba(20,14,12,.25) 38%,rgba(20,14,12,.15) 60%,rgba(20,14,12,.65) 100%)"></div>{inner}</div>'
tel=f'<svg width="38" height="38" viewBox="0 0 24 24"><path fill="{CR}" d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
call=f'''<div style="{GL};border-radius:999px;padding:16px 16px 16px 40px;display:flex;align-items:center;gap:20px">
<div style="flex:1;font-size:36px;font-weight:700">Zavolej mi 777 787 147</div>
<div style="width:82px;height:82px;border-radius:50%;background:{RED};display:flex;align-items:center;justify-content:center">{tel}</div></div>'''
P={
'1-NE-27-12-FACEBOOK-mezi-svatky':(1080,1350,'bg-post.png',head(96,118)+f'''
<div style="position:absolute;top:470px;left:96px;right:96px">{card}</div>
<div style="position:absolute;top:1066px;left:96px;right:96px">{call}</div>
<div style="position:absolute;top:1212px;left:96px;right:96px;display:flex;justify-content:space-between;font-size:28px;font-weight:600;line-height:1.4"><div>nebo mi napiš na Instagram<br>@barber.by.kate</div><div style="text-align:right">Vlassalon<br>Fanderlíkova 4600/7, Prostějov</div></div>'''),
'1-NE-27-12-post-mezi-svatky':(1080,1350,'bg-post.png',head(96,118)+f'''
<div style="position:absolute;top:470px;left:96px;right:96px">{card}</div>
<div style="position:absolute;top:1066px;left:96px;right:96px">{dm}</div>
<div style="position:absolute;top:1212px;left:96px;right:96px;display:flex;justify-content:space-between;font-size:30px;font-weight:600;line-height:1.35"><div>nebo zavolej<br>777 787 147</div><div style="text-align:right">Vlassalon<br>Fanderlíkova 4600/7, Prostějov</div></div>'''),
'2-NE-27-12-story-mezi-svatky':(1080,1920,'bg-story.png',head(250,128)+f'''
<div style="position:absolute;top:660px;left:90px;right:90px">{card}</div>
<div style="position:absolute;top:1290px;left:0;right:0;text-align:center;font-size:38px;font-weight:700">Napiš mi do DM</div>
<div style="position:absolute;top:1640px;left:0;right:0;text-align:center;font-size:30px;font-weight:600;opacity:.7">Pánský střih 179 Kč<br>Vlassalon, Fanderlíkova 4600/7, Prostějov</div>''')}
for n,(w,h,bg,b) in P.items():
    p=f'{H}/{n}.html';open(p,'w').write(page(w,h,bg,b))
    subprocess.run(['node',f'{H}/shot.js',p,f'{OUT}/{n}.png',str(w),str(h)],check=True)
    os.remove(p)
