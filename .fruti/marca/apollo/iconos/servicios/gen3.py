import sys,os
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
S=4/6.5  # pendiente de la cápsula de Apollo (dx/dy)
def trap(cx,yt,yb,ht):  # trapecio con la pendiente de la marca, tapa plana
    hb=ht+S*(yb-yt)
    return f"M{f(cx-ht)} {f(yt)}H{f(cx+ht)}L{f(cx+hb)} {f(yb)}H{f(cx-hb)}Z"
def rect(x,y,w,h): return f"M{f(x)} {f(y)}H{f(x+w)}V{f(y+h)}H{f(x)}Z"
def svg(id,nombre,paths):
    st=f".icono-{id}{{stroke-width:var(--icono-trazo,1.5)}}.icono-{id}__acento{{stroke:var(--icono-acento,currentColor)}}"
    body=''.join(f'<path class="icono-{id}__acento" d="{d}"/>' if c else f'<path d="{d}"/>' for c,d in paths)
    open(f"{out}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true" data-nombre="{nombre}"><style>{st}</style>{body}</svg>\n')
# K catálogo: 2x2, una celda es la cápsula
svg('servicios-k','K · catálogo',[(0,rect(3,3,7,7)+rect(3,14,7,7)+rect(14,14,7,7)),(1,trap(17.5,3,10,1.2))])
# T despegue: dos cápsulas en su bahía y la central despegando
svg('servicios-t','T · despegue',[(0,trap(5,14.5,19,0.6)+trap(19,14.5,19,0.6)+'M2 21.5h6M16 21.5h6M10 21.5h4M12 14v3.5'),(1,trap(12,4,11,0.9))])
# S fichas: dos fichas apiladas, la del frente con la cápsula
svg('servicios-s','S · fichas',[(0,'M7 3h12a2 2 0 0 1 2 2v12'),(0,rect(3,7,14,14)),(1,trap(10,10.5,17.5,1.2))])
