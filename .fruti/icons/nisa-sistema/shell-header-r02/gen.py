# Header del shell con los íconos aprobados · r02. Uso: python3 gen.py <carpeta icons de lucide-static> → header.html
import os,sys,json,re,base64,importlib.util as iu
D=os.path.dirname(os.path.abspath(__file__));LU=os.path.abspath(sys.argv[1]);os.chdir(D)
def carga(n,f):
    sp=iu.spec_from_file_location(n,f);m=iu.module_from_spec(sp);sp.loader.exec_module(m);os.chdir(D);return m
sec=carga('sec','../secciones-r01/gen.py');mod=sec.mod;reg=mod.reg;men=carga('men','../menu-r01/gen.py')
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
os.chdir('../menu-r01');L={k:men.cuerpo(k) for m in men.MENU for k in [m[2]]+[s[2] for s in m[3]]};os.chdir(D)
for k in('house','network','menu','panel-left','chevron-right','chevron-left','plus','x','printer'): L[k]=''.join(re.findall(r'<(?:path|circle|rect|line)[^>]*>',open(f'{LU}/{k}.svg').read()))
M=[{'id':str(i),'n':n,'l':l,'c':'m-'+mod.IDS[i],'s':[{'id':a,'n':b,'l':c,'c':'s-'+c} for a,b,c in s]} for i,n,l,s in men.MENU]
C={**{'m-'+k:u(mod.svg(k)) for k in mod.TIPOS},**{'s-'+k:u(sec.svg(k)) for k in sec.NOM},**{'r-'+k:u(reg.svg(k)) for k in reg.TIPOS}}
R=[{'id':k,'n':n,'c':'r-'+k} for k,n in reg.TIPOS.items() if k!='calidad']
AR={k:u(open(f'../areas-final/svg/{k}.svg').read()) for k in('bebidas','aguas','alimentos','suelos')}
open('header.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',f'const L={json.dumps(L)},M={json.dumps(M,ensure_ascii=False)},C={json.dumps(C)},R={json.dumps(R,ensure_ascii=False)},AR={json.dumps(AR)};'))
