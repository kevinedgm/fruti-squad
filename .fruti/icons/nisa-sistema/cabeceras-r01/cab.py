# Encabezado de ventana · Nisa Nabani · r01. El dibujo del ícono aprobado, en grande, sobre su mismo fondo.
# glifo('secciones-r01','file-check') → <svg>; peligro=True cambia azul y lima por rojo y rosa. CSS: estilos de .ca
import re,os
A=os.path.dirname(os.path.abspath(__file__))
def glifo(carpeta,nombre,peligro=False,extra=''):
    s=open(f'{A}/../{carpeta}/svg/{nombre}.svg').read();s=s[s.index('<g transform'):s.rindex('</svg>')];s=s[s.index('>')+1:s.rindex('</g>')]
    # La pieza de color va aparte para entrar un instante después
    P=re.findall(r'<g .*?</g>|<[a-z]+ [^>]*/>',s);i=next(i for i,p in enumerate(P) if '#C2D225' in p)
    d=f'<g class="g1">{"".join(P[:i])}</g><g class="g2">{"".join(P[i:])}</g>'
    if peligro: d=d.replace('#052A76','#7A150E').replace('#C2D225','#FFB1A6')
    return f'<svg class="gl{extra}" viewBox="0 0 100 104" aria-hidden="true">{d}</svg>'
CSS='''
.ca{position:relative;isolation:isolate;overflow:hidden;flex:none;display:block;min-height:136px;padding:24px 212px 24px 28px;background:#052A76;color:#fff}.ca.pe{background:#7A150E}
.ca h2{color:#fff;font-size:26px;line-height:32px;outline:0;text-wrap:balance}.ca h2.n{font-size:25px!important}.ca p{color:#DCE5FA;font-size:15px;line-height:22px;margin-top:6px}.ca.pe p{color:#FFE1DC}
.ca .gl{position:absolute;z-index:-1;right:64px;bottom:-30px;width:140px;height:146px}.ca:not(:has(.x)) .gl{right:28px}.ca .gl.al{width:108px;height:112px;bottom:10px;right:72px}
.ca .x{position:absolute;right:12px;top:12px;color:#fff}.ca .x:hover{background:rgba(255,255,255,.16);color:#fff}.ca :focus-visible{outline-color:#fff;outline-offset:-3px}
.ca .fo{display:inline-block;margin-top:12px;padding:3px 12px;border-radius:7px;background:#fff;color:#052A76;font:500 15px/22px "Google Sans Code",ui-monospace,monospace}
dialog[open] .g1{animation:sube1 .5s var(--sale) backwards}dialog[open] .g2{animation:sube2 .5s .14s cubic-bezier(.3,1.5,.5,1) backwards;transform-box:fill-box;transform-origin:50% 100%}@keyframes sube1{from{transform:translateY(46px);opacity:0}}@keyframes sube2{from{transform:translateY(20px) scale(.6);opacity:0}}
@media(max-width:700px){.ca{min-height:118px;padding:18px 134px 18px 18px}.ca h2{font-size:22px;line-height:28px}.ca p{font-size:14px;line-height:20px}.ca .gl{width:98px;height:102px;right:44px;bottom:-22px}.ca:not(:has(.x)) .gl{right:16px}.ca .gl.al{width:80px;height:83px;bottom:10px;right:50px}.ca .x{right:4px;top:6px}}
@media(prefers-reduced-motion:reduce){.g1,.g2{animation:none!important}}
'''
