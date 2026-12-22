# r04: aplauso que se lee como aplauso. La mano de atrás se dibuja ENTERA mientras las manos están abiertas
# y RECORTADA (detrás de la de delante) en cada choque; así al abrir se ven dos manos completas.
import sys,os
sys.argv=[sys.argv[0],'/tmp/claude-0/s/145265122666/scratchpad/_x']
exec(open('aplauso2.py').read().split('variantes=[]')[0])
out='r04/variantes'; os.makedirs(out,exist_ok=True)
fr=mano(.74,-18,2.6,3.2); at=mano(.66,14,-2.6,1.2,espejo=True)
at_vis=[l.difference(silueta(fr).buffer(1.5)) for l in at]
imp='M13.2 1.6l.3 2.2M16.6 2.2l-.8 2M19.6 4.4l-1.6 1.2'
OA,OF='8px 20px','14px 21px'
def css(id):
    T='1.1s'
    ab_a='translate(-1.2px,.4px) rotate(-20deg)'; ab_f='translate(1px,0) rotate(18deg)'
    def mov(ab): # abierto (acelera al cerrar) / choque (frena al abrir); 3 aplausos
        o=f'{{transform:{ab};animation-timing-function:cubic-bezier(.55,0,1,.45)}}'
        c='{transform:none;animation-timing-function:cubic-bezier(0,.55,.45,1)}'
        return f'0%,36%,72%{o}18%,54%,90%,100%{c}'.replace('0%,36%,72%','0%,36%,72%')
    return (f".icono-{id}__atras,.icono-{id}__entera{{transform-box:view-box;transform-origin:{OA}}}"
      f".icono-{id}__frente{{transform-box:view-box;transform-origin:{OF};animation:icono-{id}-frente {T} both}}"
      f".icono-{id}__atras{{animation:icono-{id}-atras {T} both,icono-{id}-recorte {T} step-end both}}"
      f".icono-{id}__entera{{opacity:0;animation:icono-{id}-atras {T} both,icono-{id}-entera {T} step-end both}}"
      f".icono-{id}__impacto{{transform-box:fill-box;transform-origin:50% 100%;animation:icono-{id}-impacto {T} ease-out both}}"
      f"@keyframes icono-{id}-atras{{{mov(ab_a)}}}@keyframes icono-{id}-frente{{{mov(ab_f)}}}"
      f"@keyframes icono-{id}-entera{{0%,28%{{opacity:1}}16%,52%,88%{{opacity:0}}}}".replace('0%,28%{opacity:1}16%,52%,88%{opacity:0}','0%{opacity:1}16%{opacity:0}28%{opacity:1}52%{opacity:0}64%{opacity:1}88%,100%{opacity:0}')
      + f"@keyframes icono-{id}-recorte{{0%{{opacity:0}}16%{{opacity:1}}28%{{opacity:0}}52%{{opacity:1}}64%{{opacity:0}}88%,100%{{opacity:1}}}}"
      f"@keyframes icono-{id}-impacto{{0%,15%{{opacity:0;transform:scale(.3)}}21%{{opacity:1;transform:scale(.9)}}32%,51%{{opacity:0;transform:scale(.5)}}57%{{opacity:1;transform:scale(.95)}}68%,87%{{opacity:0;transform:scale(.5)}}94%{{opacity:1;transform:scale(1.1)}}100%{{opacity:1;transform:none}}}}"
      f"@media (prefers-reduced-motion:reduce){{.icono-{id}__atras,.icono-{id}__frente,.icono-{id}__impacto,.icono-{id}__entera{{animation:none}}}}")
for suf,anim_ in (('',False),('-animado',True)):
    id=f'aplauso-d{suf}'
    cuerpo=(pieza(None,at,f'icono-{id}__entera') if anim_ else '')+pieza(None,at_vis,f'icono-{id}__atras')+pieza(None,fr,f'icono-{id}__frente')+f'<path class="icono-{id}__impacto" d="{imp}"/>'
    svg(id,'D · dos manos'+(' (animado)' if anim_ else ''),cuerpo,css(id) if anim_ else '')
