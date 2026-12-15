import sys,os
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
S=5.5/12  # pendiente real de la cápsula del logo
def capsula(cx,yt,h=7.2,ht=1.2,r=1.6):
    hb=ht+S*h; cy=yt+h*0.6
    return (f"M{f(cx-ht)} {f(yt)}H{f(cx+ht)}L{f(cx+hb)} {f(yt+h)}H{f(cx-hb)}Z"
            f"M{f(cx-r)} {f(cy)}a{f(r)} {f(r)} 0 1 0 {f(2*r)} 0a{f(r)} {f(r)} 0 1 0 {f(-2*r)} 0Z")
def llama(cx,yt,w=5,h=3.75):
    a=w/2; return f"M{f(cx-a)} {f(yt)}H{f(cx+a)}C{f(cx+a)} {f(yt+h*.47)} {f(cx+a*.5)} {f(yt+h*.8)} {f(cx)} {f(yt+h)}C{f(cx-a*.5)} {f(yt+h*.8)} {f(cx-a)} {f(yt+h*.47)} {f(cx-a)} {f(yt)}Z"
def rect(x,y,w,h): return f"M{f(x)} {f(y)}H{f(x+w)}V{f(y+h)}H{f(x)}Z"
def svg(id,nombre,macizo,acento):
    st=(f".icono-{id}{{stroke-width:var(--icono-trazo,1)}}"
        f".icono-{id}__macizo{{fill:currentColor;fill-rule:evenodd}}"
        f".icono-{id}__acento{{fill:var(--icono-acento,currentColor);stroke:var(--icono-acento,currentColor)}}")
    body=f'<path class="icono-{id}__macizo" d="{macizo}"/><path class="icono-{id}__acento" d="{acento}"/>'
    open(f"{out}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true" data-nombre="{nombre}"><style>{st}</style>{body}</svg>\n')
torre=lambda x,w: rect(x,3,w,5.5)+rect(x,11,w,4.5)+rect(x,18,w,3.5)
# X1 torre lateral
svg('servicios-x1','X1 · torre lateral',
    torre(3,3)+rect(6,5,4.6,1)+capsula(15.5,3)+rect(10.5,19,10,2.5), llama(15.5,12.7))
# X2 pórtico simétrico (como el logo)
svg('servicios-x2','X2 · pórtico simétrico',
    torre(2.5,2.5)+torre(19,2.5)+rect(5,5,2.1,1)+rect(16.9,5,2.1,1)+capsula(12,3)+rect(7,19,10,2.5), llama(12,12.7))
# X3 torre lateral, sin cortes en la torre (una sola masa)
svg('servicios-x3','X3 · torre maciza',
    rect(3,3,3,18.5)+rect(6,5,4.6,1)+capsula(15.5,3)+rect(10.5,19,10,2.5), llama(15.5,12.7))
# X4: torre maciza con el brazo a media cápsula (evita la lectura de horca)
svg('servicios-x4','X4 · torre maciza, brazo bajo',
    rect(3,3,3,18.5)+rect(6,7.5,3.6,1)+capsula(15.5,3)+rect(10.5,19,10,2.5), llama(15.5,12.7))
