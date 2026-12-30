# Barra vigente del ecosistema (aprobada el 2026-12-29, ../barra-final/), en una sola pieza para EncabezadoApp, AppShell, BarraLateral y AppPequena.
import os, base64
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def uri(rel, color='#234899'): return 'data:image/svg+xml;base64,' + base64.b64encode(open(os.path.join(M, rel)).read().replace('currentColor', color).encode()).decode()
# aire que trae cada sello a su derecha, en partes de su lado: se compensa para que la palabra no se mueva al cambiar de app
AIRE = {'expediente': .105, 'agenda': .135, 'compras': .046, 'farmacia': .135, 'impulsa': .021, 'grupos': .026, 'dental': .016}
NOMBRE = {'expediente': 'Expediente', 'agenda': 'Agenda', 'compras': 'Suscripciones y facturación', 'farmacia': 'Farmacia', 'impulsa': 'Impulsa', 'grupos': 'Grupos', 'dental': 'Dental'}
PALABRA = uri('final/svg/medicalmanik-palabra.svg')
AVATAR = {'dra': uri('avatares-r01/svg/dra-mini.svg'), 'equipo': uri('inicio-demo-r03/svg/equipo-mini.svg')}
CUADRITOS = '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">' + ''.join(f'<rect x="{x}" y="{y}" width="4" height="4" rx="1.3"/>' for y in (4, 10, 16) for x in (4, 10, 16)) + '</svg>'
FLECHA = '<svg class="ba-fl" width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>'
def marca(k, viva=True):
    n = NOMBRE[k]; t = 'a href="#inicio" aria-label="MedicalManik, ir al inicio"' if viva else 'span'
    return (f'<{t} class="ba-casa"><img class="ba-se" style="--d:{AIRE[k]}" src="{uri(f"final/svg/{k}.svg")}" alt=""><img class="ba-lg" src="{PALABRA}" alt=""></{t.split()[0]}>'
            f'<span class="ba-ra" aria-hidden="true"></span><span class="ba-id{" lar" if len(n) > 14 else ""}">{n}</span>')
def pildora(nombre, rol, av, extra=''):
    return f'<button type="button" class="ba-pill" aria-label="Cuenta de {nombre}" aria-expanded="false"><img src="{AVATAR[av]}" alt=""><span class="ba-q">{nombre}<small>{rol}</small></span>{FLECHA}</button>'
CSS = '''
.ba-casa{--z:44px;display:flex;align-items:center;gap:8px;min-height:48px;flex:none;border-radius:var(--radius-md,14px);padding-right:6px;text-decoration:none}a.ba-casa:hover{background:var(--manik-soft,#E9EDF5)}
.ba-se{width:var(--z);height:var(--z);display:block;transform:translateX(calc(var(--z)*var(--d)))}.ba-lg{width:157.3px;height:18px;display:block;position:relative;top:.5px}
.ba-ra{width:1px;height:28px;background:var(--line-control,#858EA5);opacity:.55;margin:0 8px 0 2px;flex:none}
.ba-id{font:500 22px/28px var(--font-display,"Outfit",sans-serif);color:var(--ink,#14213D);white-space:nowrap;min-width:0}
.ba-pill{display:flex;align-items:center;gap:10px;min-height:48px;padding:4px 12px 4px 5px;margin-left:8px;border:1px solid var(--line-control,#858EA5);border-radius:var(--radius-pill,999px);background:var(--surface,#fff);color:var(--ink,#14213D);cursor:pointer;text-align:left;flex:none}.ba-pill:hover{background:var(--manik-soft,#E9EDF5);border-color:var(--manik,#234899)}
.ba-pill img{width:38px;height:38px;border-radius:50%;display:block}.ba-q{display:grid;font:500 14.5px/18px var(--font-sans,"Lexend",sans-serif);white-space:nowrap}.ba-q small{font-size:13px;line-height:17px;font-weight:400;color:var(--muted,#4A5674)}
.ba-apps{color:var(--manik,#234899)!important}
@container (max-width:1180px){.ba-id.lar{font-size:17px;line-height:20px;white-space:normal;width:138px}}
@container (max-width:780px){.ba-casa{padding-right:8px}.ba-casa .ba-lg,.ba-ra{display:none}.ba-id{font-size:20px}}
@container (max-width:680px){.ba-casa{--z:40px}.ba-id.lar{font-size:16px;line-height:19px;width:auto;max-width:128px}.ba-pill{padding:0;border:0;background:none;margin-left:2px;min-height:44px;min-width:44px;justify-content:center}.ba-pill .ba-q,.ba-pill .ba-fl{display:none}.ba-pill img{box-shadow:0 0 0 1px var(--line-control,#858EA5)}}
@container (max-width:340px){.ba-casa{--z:36px}.ba-id{font-size:18px}.ba-id.lar{font-size:15px;line-height:18px;max-width:112px}}
'''
