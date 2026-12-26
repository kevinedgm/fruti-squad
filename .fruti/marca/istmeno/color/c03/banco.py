import math,json
from escalas import E,PASOS,cr,hex2oklch,ORO,GRANATE
LOGO='../../fuentes/logo.svg'
N,Gr,O,R,A,X,I=(E[k] for k in ('neutro','granate','oro','error','aviso','exito','info'))
W='#FFFFFF'
# --- rueda de tonos (OKLCH) ---
def rueda():
    cx,cy,r=150,150,112; s=f'<svg viewBox="-30 0 370 300" width="340" height="276" role="img" aria-label="Rueda de tonos: marca y semánticos"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#DDD2CC" stroke-width="18"/>'
    pts=[('granate (marca)',hex2oklch(GRANATE)[2],GRANATE,1),('oro (marca)',hex2oklch(ORO)[2],ORO,1),('error',hex2oklch(R[600])[2],R[600],0),('aviso',hex2oklch(A[600])[2],A[600],0),('éxito',hex2oklch(X[600])[2],X[600],0),('info',hex2oklch(I[600])[2],I[600],0)]
    def P(h,rr): a=math.radians(h-90); return cx+rr*math.cos(a), cy+rr*math.sin(a)
    for a,b in ((0,2),(1,3)):  # arcos de conflicto
        h1,h2=sorted((pts[a][1],pts[b][1])); x1,y1=P(h1,r); x2,y2=P(h2,r)
        s+=f'<path d="M{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="#D13C25" stroke-width="18" opacity=".35"/>'
    for n,h,c,m in pts:
        x,y=P(h,r); tx,ty=P(h,r+(28 if m else -34))
        s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{10 if m else 7}" fill="{c}" stroke="#1F1A19" stroke-width="{2 if m else 1}"/><text x="{tx:.1f}" y="{ty:.1f}" font-size="11" text-anchor="middle" fill="#2A2421">{n} {h:.0f}°</text>'
    return s+'</svg>'
def muestras():
    filas=''
    for k in ('neutro','granate','oro','error','aviso','exito','info'):
        celdas=''.join(f'<div class="sw" style="background:{E[k][p]};color:{"#000000" if cr(E[k][p],"#000000")>cr(E[k][p],W) else W}"><b>{p}</b><span>{E[k][p]}</span><span>⬜{cr(E[k][p],W):.1f}</span></div>' for p in PASOS)
        filas+=f'<div class="fila-sw"><span class="nom">{k}</span>{celdas}</div>'
    return filas
def chip(esc,txt,ico):
    return f'<span class="chip" style="background:{esc[100]};color:{esc[800]};border:1px solid {esc[300]}">{ico} {txt}</span>'
ICO={'ok':'✓','err':'⨯','av':'!','info':'●','reposo':'◐'}
def pantalla(titulo,primario,sobre):
    alert=lambda esc,ic,t,d: f'<div class="alerta" style="background:{esc[50]};border-color:{esc[300]};color:{esc[800]}"><b class="ic" style="background:{esc[600]};color:#fff">{ic}</b><div><b>{t}</b><br><span style="color:{N[700]}">{d}</span></div></div>'
    return (f'<div class="app"><div class="banda" style="background:{Gr[800]}"><img src="{LOGO}" alt="ISTMEÑO"></div><div class="cuerpo" style="background:{N[50]};color:{N[900]}">'
      f'<small style="color:{Gr[700]}">{titulo}</small><h3>Lotes en proceso</h3>'
      f'<div class="fila" style="border-color:{N[200]}"><b>Lote 24-031</b><span style="color:{N[600]}">Espadín</span>{chip(I,"Destilando",ICO["info"])}</div>'
      f'<div class="fila" style="border-color:{N[200]}"><b>Lote 24-030</b><span style="color:{N[600]}">Tobalá</span>{chip(N,"Reposo",ICO["reposo"])}</div>'
      f'<div class="fila" style="border-color:{N[200]}"><b>Lote 24-029</b><span style="color:{N[600]}">Espadín</span>{chip(X,"Envasado",ICO["ok"])}</div>'
      + alert(A,'!','Grado alcohólico bajo','Lote 24-031: 44% (mínimo 45%).') + alert(R,'⨯','No se guardó el registro','Falta la fecha de corte.')
      + f'<div class="bots"><button style="background:{primario};color:{sobre}">Registrar lote</button><button style="background:#fff;color:{R[700]};border:1.5px solid {R[600]}">⨯ Eliminar lote</button></div>'
      + f'<div class="campo" style="border-color:{N[500]};background:#fff;color:{N[900]}">Buscar lote…</div></div></div>')
pares=[('texto / papel',N[900],N[50]),('texto 2 / papel',N[600],N[50]),('borde de campo / blanco',N[500],W),('oro del logo / banda granate 800',ORO,Gr[800]),
 ('blanco / acción tinta (neutro 900)',W,N[900]),('blanco / acción granate 700',W,Gr[700]),('etiqueta: info 800 / info 100',I[800],I[100]),('etiqueta: éxito 800 / éxito 100',X[800],X[100]),
 ('etiqueta: neutro 800 / neutro 100',N[800],N[100]),('alerta: aviso 800 / aviso 50',A[800],A[50]),('alerta: error 800 / error 50',R[800],R[50]),('botón eliminar: error 700 / blanco',R[700],W),('icono alerta: blanco / error 600',W,R[600]),('icono alerta: blanco / aviso 600',W,A[600])]
tabla=''.join(f'<tr><td>{n}</td><td><span class="mini" style="background:{b};color:{a}">Aa</span></td><td>{cr(a,b):.1f}</td><td>{"✅" if cr(a,b)>=(3 if "borde" in n or "icono" in n or "logo" in n else 4.5) else "❌"}</td></tr>' for n,a,b in pares)
html=f'''<!doctype html><meta charset=utf-8><title>ISTMEÑO · color · ronda 3</title><style>body{{margin:0;padding:28px;background:#EFEDE8;font:14px/1.45 system-ui,sans-serif;color:#1F1A19;max-width:1100px}}h1{{font-size:22px;margin:0 0 4px}}h2{{font-size:17px;margin:26px 0 6px}}.dos{{display:grid;grid-template-columns:340px 1fr;gap:24px;align-items:center}}.fila-sw{{display:flex;gap:4px;margin:3px 0;align-items:stretch}}.nom{{width:64px;font-size:12px;font-weight:600;align-self:center}}.sw{{flex:1;border-radius:6px;padding:5px;font-size:9.5px;display:flex;flex-direction:column;line-height:1.25}}.sw b{{font-size:11px}}.pantallas{{display:grid;grid-template-columns:1fr 1fr;gap:18px}}.app{{border:1px solid #DBD2CE;border-radius:14px;overflow:hidden;background:#fff}}.banda{{padding:12px 16px}}.banda img{{height:22px;display:block}}.cuerpo{{padding:14px 16px}}.cuerpo h3{{margin:2px 0 8px;font-size:17px}}.cuerpo small{{font-weight:700;letter-spacing:.08em;font-size:11px}}.fila{{display:grid;grid-template-columns:1fr auto auto;gap:8px;align-items:center;padding:7px 0;border-bottom:1px solid}}.chip{{font-size:12px;padding:2px 8px;border-radius:99px;font-weight:600}}.alerta{{display:flex;gap:10px;border:1px solid;border-radius:10px;padding:9px 11px;margin-top:10px;font-size:13px}}.ic{{width:20px;height:20px;border-radius:99px;display:grid;place-items:center;font-size:12px;flex:none}}.bots{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}}button{{border:0;border-radius:8px;padding:10px 12px;font-weight:700;font-size:14px}}.campo{{border:1.5px solid;border-radius:8px;padding:8px 10px;margin-top:10px;font-size:13px}}table{{border-collapse:collapse;font-size:13px;background:#fff;border-radius:10px}}td{{padding:5px 10px;border-bottom:1px solid #EEE7E2}}.mini{{padding:2px 8px;border-radius:5px;font-weight:700}}ul{{margin:6px 0;padding-left:20px}}li{{margin:3px 0}}</style>
<h1>ISTMEÑO · color · ronda 3 · teoría y semánticos</h1><div>Solo tema claro. Escalas de 10 tonos por color, en OKLCH. Datos ficticios.</div>
<h2>1 · Dónde chocan la marca y los semánticos</h2><div class="dos">{rueda()}<ul>
<li><b>Granate (18°) y error (31°)</b> están a 13°: el ojo los lee como la misma familia. Si el botón principal es granate, «Registrar» y «Eliminar» se parecen.</li>
<li><b>Oro (79°) y aviso (61°)</b> están a 18°: una etiqueta dorada se lee como advertencia.</li>
<li>Éxito (149°) e info (243°) quedan lejos de la marca: libres.</li>
<li><b>Regla resultante:</b> la marca (granate y oro) vive en la identidad (banda, acceso, logo); los estados usan sus propios tonos y siempre con icono; el oro nunca indica un estado.</li></ul></div>
<h2>2 · Escalas (⬜ = contraste contra blanco)</h2>{muestras()}
<h2>3 · La decisión: ¿de qué color es la acción principal?</h2><div class="pantallas"><div><b>Opción 1 · acción en tinta (recomendada)</b>{pantalla("OPCIÓN 1 · TINTA",N[900],W)}</div><div><b>Opción 2 · acción en granate</b>{pantalla("OPCIÓN 2 · GRANATE",Gr[700],W)}</div></div>
<h2>4 · Contrastes (WCAG 2.2 AA: texto 4.5, bordes e iconos 3)</h2><table>{tabla}</table>'''
open('banco.html','w').write(html)
