# CitaCalendario: cómo aparece una cita en los espacios del calendario (Expediente y Agenda).
# Lo importa build.py; escribe project/components/CitaCalendario/.
import json, os, re

AQUI = os.path.dirname(os.path.abspath(__file__)); FIN = os.path.join(AQUI, '../citas-final')
EST = json.load(open(f'{FIN}/estados.json'))  # nombre, descripcion, color, suave
PATH = {k: re.search(r'd="([^"]+)"', open(f'{FIN}/svg/{k}.svg').read())[1] for k in EST}
def ic(k, z=20):
    return f'<svg width="{z}" height="{z}" viewBox="0 0 24 24" fill="{EST[k]["color"]}" fill-rule="evenodd" aria-hidden="true"><path d="{PATH[k]}"/></svg>'

ROW = 24  # 15 min

def cita(e, ini, fin, pac, motivo, top, mins):
    """e: indicadores; el primero es el estado actual y la alerta va al final."""
    k = e[0]; v = EST[k]; h = mins // 15 * ROW
    size = 's' if mins <= 15 else ('m' if mins <= 30 else 'l')
    label = f'{ini} a {fin}, {pac}, {motivo}. ' + ', '.join(EST[x]['nombre'] for x in e) + '.'
    hora = f'{ini} – {fin}' if size == 'l' else ini
    hh = f'<span class="h num">{hora}</span>'
    tx = f'{hh}<span class="p">{pac}</span>' if size == 'l' else f'<span class="p">{hh}{pac}</span>'
    if size == 'l': tx += f'<span class="mo">{motivo}</span>'
    if size != 's': tx += f'<span class="e">{v["nombre"]}</span>'
    barra = EST['sin-cita' if 'sin-cita' in e else k]['color']
    return (f'<button type="button" class="ci {size} k-{k}" style="top:{top * ROW // 15 + 1}px;height:{h - 3}px;--k:{barra};--kt:{v["color"]};--kf:{v["suave"]}" '
            f'aria-label="{label}"><span class="tx">{tx}</span><span class="in">{"".join(ic(x, 18 if size == "s" else 20) for x in e)}</span></button>')

DIA = [
    (['atendida', 'confirmo'], '8:00', '8:30', 'Ana Lucía Pérez', 'Control de presión', 0, 30),
    (['cancelada'], '8:30', '8:45', 'Jorge Méndez', 'Receta', 30, 15),
    (['en-sala', 'confirmo', 'alerta'], '8:45', '9:15', 'Rosa Martínez', 'Revisión de glucosa', 45, 30),
    (['en-sala', 'sin-cita', 'alerta'], '9:15', '9:30', 'Inés Vera', 'Certificado médico', 75, 15),
    (['confirmo'], '9:30', '10:30', 'Mariana Ruiz Ortega', 'Primera vez · dolor de cabeza', 90, 60),
    (['programada'], '10:30', '11:00', 'Pedro Sánchez', 'Seguimiento', 150, 30),
    (['no-confirmo'], '11:00', '11:30', 'Elena Torres', 'Resultados de laboratorio', 180, 30),
]
HORAS = ['8:00', '9:00', '10:00', '11:00']
ALTO = 210 // 15 * ROW

CSS = '''body{padding:20px}.wrap{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:28px;align-items:start}
.dh{display:flex;justify-content:space-between;align-items:baseline;margin:0 0 10px}.dh b{font:600 18px/24px var(--font-display,Outfit,sans-serif)}.dh span{font-size:14px;color:var(--muted,#4A5674)}
.dia{display:grid;grid-template-columns:48px 1fr}.gut{position:relative}.gut span{position:absolute;right:8px;transform:translateY(-8px);font:500 12px/16px var(--font-sans,Lexend,sans-serif);color:var(--muted,#4A5674);font-variant-numeric:tabular-nums}
.col{position:relative;background:var(--surface,#fff);border:1px solid var(--line,#E1E6F0);border-radius:14px;background-image:repeating-linear-gradient(to bottom,transparent 0 23px,rgba(20,33,61,.06) 23px 24px)}
.ci{position:absolute;left:6px;right:6px;border-radius:10px;background:var(--surface,#fff);border:1px solid var(--line,#E1E6F0);border-left:4px solid var(--k);padding:0 8px 0 9px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:0 10px;align-items:center;text-align:left;font:inherit;color:var(--ink,#14213D);overflow:hidden;cursor:pointer;box-shadow:var(--shadow-card,0 1px 2px rgba(20,33,61,.05))}
.ci:hover{box-shadow:var(--shadow-hover,0 8px 20px rgba(20,33,61,.08));z-index:2}.ci:focus-visible{outline:2px solid var(--focus,#234899);outline-offset:2px;z-index:2}
.tx{display:grid;min-width:0}.in{display:flex;gap:7px}.in svg,.chip svg{display:block;flex:none}
.ci .h{font-size:13px;font-weight:400;color:var(--muted,#4A5674);margin-right:7px}
.ci .p,.ci .mo{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ci .p{font-size:14px;line-height:20px;font-weight:600}.ci .mo{font-size:13px;line-height:18px;color:var(--muted,#4A5674)}
.ci .e{font-size:13px;line-height:18px;font-weight:500;color:var(--kt)}
.ci.s{border-radius:6px}.ci.l{align-items:start;padding-block:8px}
.k-atendida{box-shadow:none}.k-atendida .p,.k-cancelada .p{color:var(--muted,#4A5674);font-weight:500}
.k-en-sala{background:var(--kf)}
.k-cancelada{right:42%;border-style:dashed;border-left-style:solid;box-shadow:none}.k-cancelada .p{text-decoration:line-through}
.lg{display:grid;gap:18px;min-width:0}.lg table{border-collapse:collapse;width:100%;font-size:14px;line-height:20px}.lg th,.lg td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line,#E1E6F0);vertical-align:top}.lg th{font-weight:600;color:var(--muted,#4A5674);background:var(--surface-soft,#EEF1F7)}
.chip{display:inline-flex;align-items:center;gap:10px;font-weight:500;white-space:nowrap}.sis{font-family:ui-monospace,monospace;font-size:13px;color:var(--muted,#4A5674);white-space:nowrap}
.tm{display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap}.tm .ci{position:relative;top:auto!important;left:auto;right:auto;width:250px}.tm figure{margin:0;display:grid;gap:4px}.tm figcaption{font-size:13px;line-height:18px;color:var(--muted,#4A5674);max-width:250px}
@media (max-width:760px){.wrap{grid-template-columns:minmax(0,1fr)}.lg .sis,.lg .co{display:none}}'''

def build(P, page_head):
    gut = ''.join(f'<span style="top:{i * 4 * ROW}px">{hh}</span>' for i, hh in enumerate(HORAS))
    col = ''.join(cita(*c) for c in DIA)
    rows = ''.join(f'<tr><td><span class="chip">{ic(k, 22)}{v["nombre"]}</span></td><td>{v["descripcion"]}</td><td class="sis">{k}</td><td class="sis">{v["color"]}</td></tr>' for k, v in EST.items())
    tam = ''.join(f'<figure>{cita(e, "9:15", f, "Luis Hernández", "Certificado médico", 0, m)}<figcaption>{t}</figcaption></figure>' for e, f, m, t in [
        (['confirmo'], '9:30', 15, '15 min: hora, paciente e iconos'), (['en-sala', 'confirmo'], '9:45', 30, '30 min: suma el estado en texto'), (['en-sala', 'confirmo', 'alerta'], '10:15', 60, '60 min: suma horario completo y motivo')])
    body = (f'<div class="wrap"><div><div class="dh"><b>Martes 28</b><span>Dra. Ramírez · Consultorio 2</span></div>'
            f'<div class="dia"><div class="gut" aria-hidden="true">{gut}</div><div class="col" style="height:{ALTO}px">{col}</div></div></div>'
            f'<div class="lg"><table><thead><tr><th>Indicador</th><th>Qué significa</th><th class="co">Icono</th><th class="co">Color</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<div><p style="margin:0 0 8px;font-weight:600">Según la duración</p><div class="tm">{tam}</div></div></div></div>')
    os.makedirs(f'{P}/components/CitaCalendario', exist_ok=True)
    html = page_head('Datos', 720, body, CSS).replace('height=720 -->', 'height=720 width=1040 -->', 1)
    open(f'{P}/components/CitaCalendario/preview.html', 'w').write(html)
    open(f'{P}/components/CitaCalendario/README.md', 'w').write('''# CitaCalendario

Cómo aparece una cita en los espacios del calendario de Expediente y de Agenda.

- **Iconos:** los ocho aprobados el 2026-12-30, en `../../../../citas-final/`. No usar Lucide para estos estados.
- **Anatomía:** tarjeta blanca con una barra izquierda de 4 px, texto a la izquierda e iconos a la derecha.
- **Estado actual** (uno a la vez, siempre el primer icono): Programada, Confirmó, No confirmó, En sala, Atendida o Cancelada. Da el color a la barra y es el único escrito con texto.
- **Se le suman:** Confirmó (si ya llegó o fue atendida), Sin cita y Alerta. Máximo tres; la alerta siempre al final, pegada a la orilla derecha.
- **Sin cita** pinta la barra de violeta aunque el estado actual sea otro.
- **Según la duración** (15 min = 24 px): 15 min muestra hora, paciente e iconos; 30 min suma el estado en texto; 60 min suma horario completo y motivo.
- **Vista de semana** (columna de unos 120 px): iconos arriba junto a la hora, luego nombre y motivo; el estado en texto solo desde 60 min. En 15 min solo caben el estado y la alerta; el resto se ve al abrir la cita. Ejemplo: `../../../../calendario/agenda.html`.
- **En sala** lleva fondo suave para que se note quién espera. **Cancelada** deja libre parte del espacio en la vista de día, con borde punteado y nombre tachado, para volver a agendar.
- **Accesibilidad:** cada cita es un botón cuyo `aria-label` dice hora, paciente, motivo y todos los indicadores, aunque no quepan a la vista. Colores ≥4.5:1 sobre blanco y sobre el fondo de En sala.
- **Pendiente de definir:** si «En consulta» y «No asistió», que estaban en versiones anteriores, siguen existiendo.
- El consumidor provee: hora de inicio y fin, paciente, motivo e indicadores en orden.
''')
