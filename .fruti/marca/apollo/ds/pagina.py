"""Construye la página del sistema de diseño de Apollo (autocontenida). Uso: python3 pagina.py"""
import json, html, re
D = json.load(open('contrastes.json')); T = D['tokens']
marca_css = open('../final/apollo-marca.css').read(); ds_css = open('apollo-ds.css').read()
def svg(p, n): return re.sub(r'<\?xml[^>]*>', '', open(p).read()).replace('<svg ', f'<svg width="{n}" height="{n}" ', 1)
ic = {k: svg(f'../iconos/estado/estado-{k}.svg', 18) for k in ['apagado', 'despegando', 'activo', 'fallo']}
serv = svg('../iconos/servicios/servicios.svg', 20)
logo = re.sub(r'<\?xml[^>]*>', '', open('../final/logotipo-horizontal.svg').read()).replace('<svg ', '<svg height="44" role="img" aria-label="Apollo, Centro de lanzamiento" ', 1)
VAR = {'papel':'fondo','superficie':'superficie','superficie_2':'superficie-2','linea':'linea','borde_control':'borde-control','texto':'texto','texto_2':'texto-2',
       'marca':'marca','sobre_marca':'sobre-marca','marca_hover':'marca-hover','marca_suave':'marca-suave','exito':'exito','exito_suave':'exito-suave',
       'error':'error','error_suave':'error-suave','aviso':'aviso','aviso_suave':'aviso-suave','neutro_suave':'neutro-suave'}
def scope(t, sombra): return ';'.join(f'--ap-{v}:{T[t][k]}' for k, v in VAR.items()) + f';--ap-sombra:{sombra};--icono-acento:{T[t]["marca"]};--g-color-brand:{T[t]["marca"]}'
SC = scope('claro', '0 1px 2px rgba(11,10,20,.06),0 4px 12px rgba(11,10,20,.06)'); SO = scope('oscuro', 'none')

EST = [('activo', 'Activo', 'exito'), ('despegando', 'Despegando', 'marca'), ('fallo', 'Falló', 'error'), ('apagado', 'Apagado', 'neutro')]
def insignia(k, t, c):
    col = 'var(--ap-texto-2)' if c == 'neutro' else f'var(--ap-{c})'
    return f'<span class="ins" style="--c:{col};--cs:var(--ap-{c}-suave)">{t}</span>'
def comp(cuerpo): return f'<div class="duo"><div class="tema t-claro" style="{SC}">{cuerpo}</div><div class="tema t-oscuro" style="{SO}">{cuerpo}</div></div>'

botones = comp('''<div class="fila"><button class="btn pri">Lanzar</button><button class="btn pri es-hover">Hover</button><button class="btn pri es-foco">Foco</button><button class="btn pri" disabled>Deshabilitado</button></div>
<div class="fila"><button class="btn sec">Detener</button><button class="btn sec es-hover">Hover</button><button class="btn sec es-foco">Foco</button><button class="btn sec" disabled>Deshabilitado</button></div>
<div class="fila"><button class="btn pel">Eliminar entorno</button><button class="btn fan">Ver registros</button></div>''')
campos = comp('''<label class="campo"><span>Puerto</span><input value="3000" inputmode="numeric"></label>
<label class="campo"><span>Comando</span><input class="es-foco" value="npm run dev"></label>
<label class="campo con-error"><span>Directorio</span><input value="~/proyectos/api" aria-invalid="true"><small>La carpeta no existe.</small></label>
<label class="campo"><span>Rama</span><input value="main" disabled></label>''')
insignias = comp('<div class="fila">' + ''.join(f'<span class="par-ins">{ic[k]}{insignia(k, t, c)}</span>' for k, t, c in EST) + '</div>')
FILAS = [('api-pagos', '3000', 'activo', '2 h 14 min'), ('web-admin', '5173', 'despegando', '—'), ('cola-correos', '6379', 'fallo', '—'), ('db-reportes', '5432', 'apagado', '—')]
def fila_tabla(n, p, k, tiempo):
    _, t, c = next(e for e in EST if e[0] == k)
    acc = {'activo': 'Detener', 'despegando': 'Detener', 'fallo': 'Reintentar', 'apagado': 'Lanzar'}[k]
    cls = 'pri' if k == 'apagado' else 'sec'
    return f'<tr><td><span class="par-ins">{ic[k]}<b>{n}</b></span></td><td class="mono">:{p}</td><td>{insignia(k, t, c)}</td><td class="mono">{tiempo}</td><td class="der"><button class="btn {cls} chico">{acc}</button></td></tr>'
tabla = comp('<div class="tabla-env"><table><thead><tr><th>Servicio</th><th>Puerto</th><th>Estado</th><th>En marcha</th><th class="der">Acción</th></tr></thead><tbody>' + ''.join(fila_tabla(*f) for f in FILAS) + '</tbody></table></div>')
tarjeta = comp(f'''<article class="tarjeta"><header><span class="par-ins">{ic["activo"]}<b>api-pagos</b></span>{insignia("activo","Activo","exito")}</header>
<dl><div><dt>Puerto</dt><dd class="mono">3000</dd></div><div><dt>Comando</dt><dd class="mono">npm run dev</dd></div><div><dt>En marcha</dt><dd class="mono">2 h 14 min</dd></div></dl>
<footer><button class="btn sec chico">Ver registros</button><button class="btn sec chico">Detener</button></footer></article>''')
nav = comp(f'''<nav class="nav" aria-label="Principal"><a class="activo" aria-current="page" href="#">{serv}<span>Servicios</span></a><a href="#"><span class="punto" aria-hidden="true"></span><span>Registros</span></a><a href="#"><span class="punto" aria-hidden="true"></span><span>Ajustes</span></a></nav>''')

pares = ''.join(f'<tr><td>{"Claro" if f["tema"]=="claro" else "Oscuro"}</td><td>{html.escape(f["par"].replace("_"," "))}</td><td class="mono">{f["ratio"]:.1f}:1</td><td class="mono">≥ {f["minimo"]}</td><td>{"cumple" if f["cumple"] else "NO"}</td></tr>' for f in D['pares'])
def muestra(n, k, uso):
    return f'<div class="sw"><div class="duo-c"><span style="background:{T["claro"][k]}"></span><span style="background:{T["oscuro"][k]}"></span></div><b>{n}</b><code>--ap-{VAR[k]}</code><small>{uso}</small></div>'
colores = ''.join([muestra('Marca', 'marca', 'Acción principal, foco, enlaces, despegando'), muestra('Éxito', 'exito', 'Activo: el servicio corre'),
                   muestra('Error', 'error', 'Falló'), muestra('Aviso', 'aviso', 'Advertencias no bloqueantes'), muestra('Texto', 'texto', 'Texto principal'),
                   muestra('Texto 2', 'texto_2', 'Secundario y apagado'), muestra('Superficie', 'superficie', 'Tarjetas, tablas, paneles'), muestra('Fondo', 'papel', 'Fondo de la app'),
                   muestra('Borde de control', 'borde_control', 'Campos y botón secundario (3:1)'), muestra('Línea', 'linea', 'Divisiones (decorativa)')])
escala = ''.join(f'<div class="esc"><code>{v}</code><span style="font:var({v})">{ej}</span></div>' for v, ej in [
    ('--ap-t-display', 'Centro de lanzamiento'), ('--ap-t-pantalla', 'Servicios'), ('--ap-t-seccion', 'Entornos en marcha'),
    ('--ap-t-texto', 'Lanza, vigila y detén tus entornos de desarrollo.'), ('--ap-t-ui', 'api-pagos · Detener'), ('--ap-t-pequena', 'Última salida hace 3 min'), ('--ap-t-meta', ':3000 · PID 48213 · 2 h 14 min')])
n_pares = len(D['pares'])
pagina = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sistema de diseño Apollo</title>
<meta name="claude:search" content="Sistema de diseño de Apollo, Centro de lanzamiento: principios, tokens de color con contrastes verificados, escala tipográfica, iconos sólidos y componentes con estados (botones, campos, insignias, tabla, tarjeta, navegación) en tema claro y oscuro. Guía de interfaz o design system.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap">
<style>{marca_css}
{ds_css}
*{{box-sizing:border-box;min-width:0}} body{{margin:0;background:var(--ap-fondo);color:var(--ap-texto);font:var(--ap-t-texto);overflow-x:clip}}
.band{{padding-block:clamp(28px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px));border-bottom:1px solid var(--ap-linea)}}
.in{{max-width:1180px;margin:0 auto;display:grid;gap:20px}} h1{{font:var(--ap-t-display);margin:0}} h2{{font:var(--ap-t-pantalla);margin:0}} h3{{font:var(--ap-t-seccion);margin:8px 0 0;font-size:17px}}
p{{margin:0;max-width:68ch}} code,.mono{{font-family:var(--ap-mono);font-size:12.5px}} small{{color:var(--ap-texto-2);font-size:13px}}
.portada{{background:var(--superficie-portada);color:#EEEAF8;margin-top:calc(-1*env(safe-area-inset-top,0px));padding-top:calc(env(safe-area-inset-top,0px) + 3rem)}}
.portada{{--superficie-portada:radial-gradient(circle at 85% 40%,#5B36D6 0,#1A0F4A 30%,#07061A 65%)}} .portada p{{color:#C9C3E3;font-size:18px}}
.portada svg{{color:#EEEAF8;--sello-acento-a:#9B6BFF;--sello-acento-b:#E6DBFF}}
.princ{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}} .princ div{{background:var(--ap-superficie);border:1px solid var(--ap-linea);border-radius:var(--ap-r-tarjeta);padding:18px;display:grid;gap:6px}}
.duo{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:12px}}
.tema{{background:var(--ap-fondo);color:var(--ap-texto);border-radius:var(--ap-r-tarjeta);padding:18px;display:grid;gap:12px;border:1px solid var(--ap-linea);font:var(--ap-t-ui)}}
.fila{{display:flex;flex-wrap:wrap;gap:10px;align-items:center}}
.btn{{font:600 14px/1 var(--ap-font);height:var(--ap-alto-control);padding:0 14px;border-radius:var(--ap-r-control);cursor:pointer;transition:background var(--ap-mov-rapido)}}
.btn.chico{{height:28px;padding:0 10px;font-size:13px}}
.pri{{background:var(--ap-marca);color:var(--ap-sobre-marca);border:1px solid var(--ap-marca)}} .pri:hover,.pri.es-hover{{background:var(--ap-marca-hover);border-color:var(--ap-marca-hover)}}
.sec{{background:var(--ap-superficie);color:var(--ap-texto);border:1px solid var(--ap-borde-control)}} .sec:hover,.sec.es-hover{{background:var(--ap-superficie-2)}}
.pel{{background:transparent;color:var(--ap-error);border:1px solid var(--ap-error)}} .fan{{background:transparent;color:var(--ap-marca);border:1px solid transparent;text-decoration:underline;text-underline-offset:3px}}
.btn:focus-visible,.btn.es-foco,input:focus-visible,input.es-foco,.nav a:focus-visible{{outline:var(--ap-foco);outline-offset:var(--ap-foco-sep)}}
.btn:disabled,input:disabled{{opacity:.45;cursor:not-allowed}}
.campo{{display:grid;gap:4px;font:var(--ap-t-pequena)}} .campo span{{font-weight:600;color:var(--ap-texto)}}
input{{font:var(--ap-t-ui);font-size:16px;height:var(--ap-alto-control);padding:0 10px;border-radius:var(--ap-r-control);border:1px solid var(--ap-borde-control);background:var(--ap-superficie);color:var(--ap-texto);width:100%}}
.con-error input{{border-color:var(--ap-error)}} .con-error small{{color:var(--ap-error)}}
.ins{{display:inline-flex;align-items:center;font:600 12px/1 var(--ap-font);padding:4px 7px;border-radius:var(--ap-r-insignia);color:var(--c);background:var(--cs);border:1px solid color-mix(in srgb,var(--c) 35%,transparent)}}
.par-ins{{display:inline-flex;align-items:center;gap:8px}} .par-ins svg{{flex:none}}
.tabla-env{{overflow-x:auto;background:var(--ap-superficie);border:1px solid var(--ap-linea);border-radius:var(--ap-r-tarjeta)}}
table{{width:100%;border-collapse:collapse;font:var(--ap-t-ui)}} th{{text-align:left;font:600 12px var(--ap-font);color:var(--ap-texto-2);padding:8px 12px;border-bottom:1px solid var(--ap-linea)}}
td{{padding:7px 12px;border-bottom:1px solid var(--ap-linea);white-space:nowrap}} tr:last-child td{{border-bottom:0}} .der{{text-align:right}} tbody tr:hover{{background:var(--ap-superficie-2)}}
.tarjeta{{background:var(--ap-superficie);border:1px solid var(--ap-linea);border-radius:var(--ap-r-tarjeta);box-shadow:var(--ap-sombra);padding:14px 16px;display:grid;gap:12px}}
.tarjeta header,.tarjeta footer{{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}} .tarjeta footer{{justify-content:flex-end}}
dl{{margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}} dt{{font:var(--ap-t-pequena);color:var(--ap-texto-2)}} dd{{margin:0}}
.nav{{display:flex;flex-direction:column;gap:2px;background:var(--ap-superficie);border:1px solid var(--ap-linea);border-radius:var(--ap-r-tarjeta);padding:6px;max-width:240px}}
.nav a{{display:flex;align-items:center;gap:10px;padding:0 10px;height:36px;border-radius:var(--ap-r-control);color:var(--ap-texto);text-decoration:none;font-weight:600}}
.nav a:hover{{background:var(--ap-superficie-2)}} .nav a.activo{{background:var(--ap-marca-suave);color:var(--ap-marca)}} .nav .punto{{width:20px;height:20px;display:inline-block;border-radius:4px;background:var(--ap-superficie-2)}}
.sws{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}} .sw{{display:grid;gap:3px;background:var(--ap-superficie);border:1px solid var(--ap-linea);border-radius:var(--ap-r-tarjeta);padding:10px;font:var(--ap-t-pequena)}}
.duo-c{{display:grid;grid-template-columns:1fr 1fr;height:44px;border-radius:6px;overflow:hidden;border:1px solid var(--ap-linea);margin-bottom:6px}}
.esc{{display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;align-items:baseline;padding:8px 0;border-bottom:1px solid var(--ap-linea)}} @media(max-width:560px){{.esc{{grid-template-columns:1fr;gap:2px}}}}
.cont{{overflow-x:auto;max-height:420px;overflow-y:auto;border:1px solid var(--ap-linea);border-radius:var(--ap-r-tarjeta);background:var(--ap-superficie)}} .cont td{{white-space:normal}}
ul.reglas{{margin:0;padding-left:20px;display:grid;gap:6px;max-width:72ch}}
.mapa td,.mapa th{{white-space:normal}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
</style></head><body>
<header class="band portada"><div class="in">{logo}<h1>Sistema de diseño</h1><p>La capa de marca sobre la que se construye la interfaz de Apollo: tokens, reglas de uso y componentes con la marca aplicada, en claro y oscuro.</p></div></header>
<section class="band"><div class="in"><h2>Principios</h2><div class="princ">
<div><b>De un vistazo</b><p>El estado se lee de reojo: forma del icono, texto y color juntos. Nunca solo color.</p></div>
<div><b>El violeta es la ignición</b><p>Marca, acción principal y el momento de encender. Activo es verde, falló es rojo Marte.</p></div>
<div><b>Masa y cortes</b><p>Superficies limpias, esquinas casi rectas, iconos sólidos. Sin estrellas, planetas ni órbitas de adorno.</p></div></div></div></section>
<section class="band"><div class="in"><h2>Color</h2><p>Cada muestra: izquierda claro, derecha oscuro. Los componentes consumen <code>--ap-*</code>; nunca un hex suelto.</p><div class="sws">{colores}</div>
<h3>Estados del servicio: semáforo</h3>{insignias}
<h3>Contrastes calculados ({n_pares} pares, todos cumplen)</h3><div class="cont"><table><thead><tr><th>Tema</th><th>Par</th><th>Ratio</th><th>Mínimo</th><th></th></tr></thead><tbody>{pares}</tbody></table></div></div></section>
<section class="band"><div class="in"><h2>Tipografía</h2><p>Sora para todo; JetBrains Mono para puertos, PID, tiempos y comandos. Escala densa para una app de escritorio.</p><div>{escala}</div></div></section>
<section class="band"><div class="in"><h2>Iconos</h2><ul class="reglas"><li>Familia sólida como el símbolo: masas rellenas, cortes de 1.5, <code>--icono-trazo: 1</code> solo para redondear.</li>
<li>Violeta (<code>--icono-acento</code>) en un único elemento de energía: la llama. El color de estado vive en la insignia, no en el icono.</li>
<li>Los estados se distinguen por la forma (posición de la nave), con texto visible al lado.</li><li>No se mezclan con iconos de línea (Lucide) en la misma barra o menú; si falta uno, se diseña en la familia sólida.</li></ul>
<div class="fila">{serv}<span>servicios</span>{"".join(ic[k] for k in ic)}<span>estado</span></div></div></section>
<section class="band"><div class="in"><h2>Componentes</h2>
<h3>Botones: primario, secundario, peligro, fantasma</h3>{botones}
<h3>Campos: normal, foco, error, deshabilitado</h3>{campos}
<h3>Tabla densa: lista de servicios</h3>{tabla}
<h3>Tarjeta de servicio</h3>{tarjeta}
<h3>Navegación</h3>{nav}<p><small>Registros y Ajustes aún no tienen icono: el hueco marca su lugar. Se diseñan en la familia sólida cuando se necesiten.</small></p>
<p><small>Los estados «hover» y «foco» se muestran fijos para revisarlos; en la interfaz responden al puntero y al teclado. Una sola acción primaria por fila: «Lanzar» cuando el servicio está apagado.</small></p></div></section>
<section class="band"><div class="in"><h2>Superficies de marca</h2><ul class="reglas"><li><b>Sí</b> lleva el degradado Púlsar: icono de la app, panel de acceso, portadas (como la de esta página).</li>
<li><b>No</b> lo lleva: botones, texto, insignias, tablas, fondos de trabajo. En la interfaz el violeta es plano.</li><li>En oscuro, el violeta de interfaz es claro (<code>#A585FF</code>) con texto oscuro encima.</li></ul></div></section>
<section class="band"><div class="in"><h2>Accesibilidad (WCAG 2.2 AA)</h2><ul class="reglas">
<li>Contraste: los {n_pares} pares de arriba están calculados desde los tokens; texto ≥ 4.5:1, bordes de control ≥ 3:1.</li>
<li>Foco visible: 2 px en el color de marca, separado 2 px (contraste ≥ 4.5:1 sobre todas las superficies).</li>
<li>Objetivos: controles de 32 px de alto (mínimo 24 px); filas de tabla con la acción a la derecha.</li>
<li>Estado nunca solo por color: icono con forma distinta y texto visible.</li><li>Movimiento: el parpadeo de «despegando» dura 4.8 s y se apaga con movimiento reducido.</li></ul></div></section>
<section class="band"><div class="in"><h2>Archivos y mapa</h2><p><code>final/apollo-marca.css</code> (marca) y después <code>ds/apollo-ds.css</code> (esta capa). Ambos generados; se cambian desde <code>sello.config.json</code> y <code>ds/tokens.py</code>.</p>
<div class="tabla-env"><table class="mapa"><thead><tr><th>Token de Apollo</th><th>Token del sistema</th><th>Nota</th></tr></thead><tbody>
<tr><td><code>--g-color-brand</code></td><td>color primario (Grana)</td><td>supuesto: el proyecto usa Grana</td></tr>
<tr><td><code>--ap-exito / --ap-error / --ap-aviso</code></td><td><code>--g-color-success / danger / warning</code></td><td>supuesto, igual que arriba</td></tr>
<tr><td><code>--apollo-font</code></td><td>familia base</td><td>Sora</td></tr><tr><td><code>--icono-trazo</code></td><td>grosor de iconos</td><td>1 (familia sólida)</td></tr></tbody></table></div></div></section>
</body></html>'''
open('apollo-ds.html', 'w').write(pagina); print('ok apollo-ds.html', len(pagina))
