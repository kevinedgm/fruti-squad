import sys,os
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
S=4/6.5
def trap(cx,yt,yb,ht):
    hb=ht+S*(yb-yt); return f"M{f(cx-ht)} {f(yt)}H{f(cx+ht)}L{f(cx+hb)} {f(yb)}H{f(cx-hb)}Z"
def svg(id,nombre,paths):
    st=f".icono-{id}{{stroke-width:var(--icono-trazo,1.5)}}.icono-{id}__acento{{stroke:var(--icono-acento,currentColor)}}"
    body=''.join(f'<path class="icono-{id}__acento" d="{d}"/>' if c else f'<path d="{d}"/>' for c,d in paths)
    open(f"{out}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true" data-nombre="{nombre}"><style>{st}</style>{body}</svg>\n')
# U torre de servicio: torre con brazo hacia la cápsula, plataforma con foso
svg('servicios-u','U · torre',[
 (0,'M4 21.5V3M8.5 21.5V3M4 7.5h4.5M4 12.5h4.5M8.5 7.5h3M2 21.5h20M12 21.5v-3h8v3'),
 (1,trap(16,4.5,11,1))])
# V campo: plataforma con foso y la cápsula lista encima
svg('servicios-v','V · campo',[
 (0,'M2 21.5h20M5 21.5l2-5h10l2 5M10 21.5v-2.5h4v2.5'),
 (1,trap(12,3,10,1.2)),(0,'M12 13v0.5')])
# W pórtico: estructura sobre la plataforma con la cápsula dentro
svg('servicios-w','W · pórtico',[
 (0,'M4 21.5V3.5h16v18M2 21.5h20M8.5 21.5V18h7v3.5'),
 (1,trap(12,7.5,14,0.9))])
# U2: cápsula asentada sobre la plataforma, brazo a su altura
svg('servicios-u2','U2 · torre, cápsula en plataforma',[
 (0,'M4 21.5V3M8.5 21.5V3M4 8.5h4.5M4 14h4.5M8.5 10h2M2 21.5h20M12 21.5v-4h8v4'),
 (1,trap(16,8,14.5,1))])
