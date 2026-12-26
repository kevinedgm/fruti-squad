import re,sys
from shapely.geometry import Polygon
s=open(sys.argv[1]).read()
d=re.search(r'id="gold-base"[^>]*?d="([^"]+)"',s).group(1)
subs=[]
for chunk in re.findall(r'M[^M]+',d):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',chunk)]
    subs.append(Polygon(pts))
subs=[(p.area,p) for p in subs]; subs.sort(key=lambda x:-x[0])
print(len(subs)); print([round(a) for a,_ in subs[:16]])
keep=[p for a,p in subs if a>1000]
dd=' '.join('M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in list(p.exterior.coords)[:-1])+' Z' for p in keep)
minx=min(p.bounds[0] for p in keep);miny=min(p.bounds[1] for p in keep);maxx=max(p.bounds[2] for p in keep);maxy=max(p.bounds[3] for p in keep)
vb=f'{minx-4:.0f} {miny-4:.0f} {maxx-minx+8:.0f} {maxy-miny+8:.0f}'
open(sys.argv[2],'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="ISTMEÑO"><path fill="#DFA015" fill-rule="evenodd" d="{dd}"/></svg>\n')
print('viewBox',vb)
