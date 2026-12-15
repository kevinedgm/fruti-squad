import sys,os
from shapely.geometry import Polygon,LineString,MultiLineString
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
f=lambda v: ('%.2f'%v).rstrip('0').rstrip('.')
def pts(cx,y0,k):
    R=[(1,0),(5,6.5),(3.5,6.5),(3.5,10.5),(6.5,13.5),(6.5,16.5),(3.5,15)]
    right=[(cx+x*k,y0+y*k) for x,y in R]
    left=[(cx-x*k,y0+y*k) for x,y in reversed(R)]
    return right+left
def d_poly(p): return 'M'+'L'.join(f"{f(x)} {f(y)}" for x,y in p)+'Z'
def flame(cx,y0,k):
    y=y0+15*k+3; return f"M{f(cx-1.4*k)} {f(y)}Q{f(cx)} {f(y+2.8*k)} {f(cx+1.4*k)} {f(y)}"
def svg(id,nombre,paths):
    st=f".icono-{id}{{stroke-width:var(--icono-trazo,1.5)}}.icono-{id}__acento{{stroke:var(--icono-acento,currentColor)}}"
    body=''.join(f'<path class="icono-{id}__acento" d="{d}"/>' if c else f'<path d="{d}"/>' for c,d in paths)
    open(f"{out}/{id}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="icono icono-{id}" aria-hidden="true" data-nombre="{nombre}"><style>{st}</style>{body}</svg>\n')
# G nave sola
svg('servicios-g','G · nave',[(0,d_poly(pts(12,2,1))),(1,flame(12,2,1))])
# H pila: nave delante + otra detras
k=0.8; fp=pts(9.5,5,k); bp=pts(14.5,1.5,k)
front=Polygon(fp); back=LineString(bp+[bp[0]])
vis=back.difference(front.buffer(1.6,join_style=2))
segs=[vis] if vis.geom_type=='LineString' else list(vis.geoms)
dd=''.join('M'+'L'.join(f"{f(x)} {f(y)}" for x,y in s.coords) for s in segs if s.length>0.8)
svg('servicios-h','H · pila de naves',[(0,d_poly(fp)),(1,flame(9.5,5,k)),(0,dd)])
# I hangar
k=0.62; y0=8.3
svg('servicios-i','I · hangar',[(0,'M3 21.5V11a9 9 0 0 1 18 0v10.5M2 21.5h20'),(0,d_poly(pts(12,y0,k)))])
