import html
OPC=[('a','A · Nunito','Nunito','Nunito','Terminaciones redondeadas: hace eco de las letras redondas del logo.','Puede verse blanda o infantil en una herramienta de trabajo.'),
     ('b','B · IBM Plex Sans','IBM Plex Sans','IBMPlexSans','Industrial y precisa: la destilería como planta de producción.','Fría; no dialoga con el carácter artesanal del logo.'),
     ('c','C · Archivo','Archivo','Archivo','Grotesca latinoamericana (Omnibus-Type), compacta y firme: densa para datos sin perder calidez.','Menos personalidad propia: el carácter lo pone el logo.')]
ff=''.join(f"@font-face{{font-family:'{fam}';src:url(../../fuentes/tipos/{slug}-{w}.ttf);font-weight:{w}}}" for _,_,fam,slug,_,_ in OPC for w in (400,600,700))
LOTES=[('24-031','Espadín','47.5','1 240','12 dic','info','Destilando'),('24-030','Tobalá','51.2','  380','08 dic','neutro','Reposo'),('24-029','Espadín','48.0','2 115','01 dic','exito','Envasado')]
ICO={'info':'●','neutro':'◐','exito':'✓'}
def tarjeta(pid,tit,fam,idea,riesgo):
    filas=''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="n">{c} %</td><td class="n">{d} L</td><td class="n">{e}</td><td><span class="chip" style="background:var(--ist-{k}-100);color:var(--ist-{k}-800);border:1px solid var(--ist-{k}-300)">{ICO[k]} {s}</span></td></tr>' for a,b,c,d,e,k,s in LOTES)
    return (f'<section><h2>{tit}</h2><p class="idea">{html.escape(idea)} <i>Riesgo: {html.escape(riesgo)}</i></p>'
      f'<div class="app" style="font-family:\'{fam}\'"><div class="banda"><img src="../../fuentes/logo.svg" alt="ISTMEÑO"><nav><span class="on">Producción</span><span>Inventario</span><span>Trazabilidad</span></nav></div>'
      f'<div class="cuerpo"><small>PRODUCCIÓN · DICIEMBRE</small><h1>Lotes en proceso</h1><p class="lead">Registra cada corte de destilación para mantener la trazabilidad del lote, desde la piña hasta la botella.</p>'
      f'<div class="kpis"><div><span>Litros destilados</span><b>3 735 L</b></div><div><span>Grado promedio</span><b>48.9 %</b></div><div><span>Lotes activos</span><b>12</b></div></div>'
      f'<table><thead><tr><th>Lote</th><th>Agave</th><th class="n">Alc.</th><th class="n">Volumen</th><th class="n">Fecha</th><th>Estado</th></tr></thead><tbody>{filas}</tbody></table>'
      f'<div class="acc"><button>Registrar lote</button><div class="campo">Buscar lote o agave…</div></div></div></div></section>')
h=f'''<!doctype html><meta charset=utf-8><title>ISTMEÑO · tipografía · ronda 1</title><link rel="stylesheet" href="../../final/istmeno-color.css"><style>{ff}
body{{margin:0;padding:28px;background:#EFEDE8;font:14px/1.45 system-ui,sans-serif;color:#1F1A19;max-width:980px}}h2{{font-size:17px;margin:26px 0 2px}}.idea{{margin:0 0 10px;color:#555}}.idea i{{color:#7a4b3a;font-style:normal}}
.app{{border:1px solid var(--ist-linea);border-radius:14px;overflow:hidden;background:var(--ist-papel);color:var(--ist-texto);font-variant-numeric:tabular-nums}}
.banda{{background:var(--ist-marca);padding:12px 18px;display:flex;align-items:center;gap:28px}}.banda img{{height:26px}}nav{{display:flex;gap:18px;color:#F6E7E9;font-weight:600;font-size:14px}}nav .on{{color:#fff;border-bottom:2px solid var(--ist-oro-logo);padding-bottom:2px}}
.cuerpo{{padding:18px 20px}}small{{font-weight:700;letter-spacing:.08em;font-size:11.5px;color:var(--ist-marca-texto)}}h1{{font-size:26px;line-height:1.15;margin:4px 0 6px;font-weight:700;letter-spacing:-.01em}}.lead{{margin:0 0 14px;color:var(--ist-texto-2);font-size:15px;max-width:60ch}}
.kpis{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:14px}}.kpis div{{background:#fff;border:1px solid var(--ist-linea);border-radius:10px;padding:10px 12px}}.kpis span{{display:block;font-size:12.5px;color:var(--ist-texto-2)}}.kpis b{{font-size:24px;font-weight:700}}
table{{width:100%;border-collapse:collapse;font-size:14px;background:#fff;border:1px solid var(--ist-linea);border-radius:10px;overflow:hidden}}th{{text-align:left;font-size:12px;font-weight:600;color:var(--ist-texto-2);padding:8px 10px;border-bottom:1px solid var(--ist-linea)}}td{{padding:8px 10px;border-bottom:1px solid var(--ist-linea)}}.n{{text-align:right}}.chip{{font-size:12px;padding:2px 8px;border-radius:99px;font-weight:600;white-space:nowrap}}
.acc{{display:flex;gap:10px;margin-top:14px}}button{{font:inherit;font-weight:700;background:var(--ist-accion);color:var(--ist-sobre-accion);border:0;border-radius:8px;padding:10px 16px}}.campo{{flex:1;border:1.5px solid var(--ist-borde-control);border-radius:8px;padding:9px 12px;background:#fff;color:var(--ist-texto-2)}}</style>
<div style="font-size:22px;font-weight:700">ISTMEÑO · tipografía · ronda 1</div><div>Una familia para texto y datos (cifras tabulares). Colores congelados, solo tema claro. Datos ficticios.</div>
{"".join(tarjeta(p,t,f,i,r) for p,t,f,_,i,r in OPC)}'''
open('banco.html','w').write(h)
