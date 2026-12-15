import sys,os
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
def ship(cx,ty,k,flame=True,flaps=True):
    p=[]; cap=5.5*k
    p.append(('cap',f"M{f(cx-1*k)} {f(ty)}H{f(cx+1*k)}L{f(cx+3.5*k)} {f(ty+cap)}H{f(cx-3.5*k)}Z"))
    bt=ty+cap+3; bb=bt+7*k; w=3*k
    p.append(('',f"M{f(cx-w)} {f(bt)}H{f(cx+w)}V{f(bb)}H{f(cx-w)}Z"))
    if flaps:
        y0=bt+0.45*(bb-bt); d=2.3*k
        p.append(('',f"M{f(cx-w)} {f(y0)}L{f(cx-w-d)} {f(y0+d)}V{f(bb+1*k)}L{f(cx-w)} {f(bb)}M{f(cx+w)} {f(y0)}L{f(cx+w+d)} {f(y0+d)}V{f(bb+1*k)}L{f(cx+w)} {f(bb)}"))
    if flame:
        y=bb+3
        p.append(('acento',f"M{f(cx-1.3*k)} {f(y)}Q{f(cx)} {f(y+2.6*k)} {f(cx+1.3*k)} {f(y)}"))
    return p,bb
def svg(id,nombre,paths):
    st=f".icono-{id}{{stroke-width:var(--icono-trazo,1.5)}}.icono-{id}__acento{{stroke:var(--icono-acento,currentColor)}}"
    body=''.join(f'<path class="icono-{id}__acento" d="{d}"/>' if c=='acento' else f'<path d="{d}"/>' for c,d in paths)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true" data-nombre="{nombre}"><style>{st}</style>{body}</svg>\n'
    open(f"{out}/{id.replace('servicios-','servicios-')}.svg",'w').write(s)
# A hangar: arco + nave dentro
p,_=ship(12,7.2,0.72,flame=False)
p=[('','M3 21.5V11a9 9 0 0 1 18 0v10.5M2 21.5h20')]+[('acento' if c=='cap' else c,d) for c,d in p]
svg('servicios-d','D · hangar',p)
# B plataforma: nave + torre de servicio + base
p,_=ship(9,2,0.95,flame=False)
p=[('acento' if c=='cap' else c,d) for c,d in p]
p+= [('','M18.5 3.5V21.5M18.5 8h-2.5M18.5 13.5h-2.5'),('','M3 21.5h18')]
svg('servicios-e','E · plataforma',p)
# C flota: nave delante + nave detras asomando
p1,_=ship(15,4,0.9,flame=True)
# nave trasera: solo capsula y borde izquierdo del cuerpo
k=0.75;cx=6.5;ty=2
p2=[('',f"M{f(cx-1*k)} {f(ty)}H{f(cx+1*k)}L{f(cx+3.5*k)} {f(ty+5.5*k)}H{f(cx-3.5*k)}Z"),('',f"M{f(cx-3*k)} {f(ty+5.5*k+3)}V18.5")]
svg('servicios-f','F · flota',p1+p2)
