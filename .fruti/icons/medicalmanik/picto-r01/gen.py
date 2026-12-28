# Sellos dibujados con Picto · r01 (2026-12-28). Uso: python3 gen.py → svg/<familia>-<app>.svg (línea, contrato Picto), sellos/ y propuesta.html
import os,re,json,base64,importlib.util
D=os.path.dirname(os.path.abspath(__file__));sp=importlib.util.spec_from_file_location('fa',D+'/../sellos-familia-r01/gen.py');g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g)
AZ,TE,PAL='#22499A','#14829B','#B9EAF1'
DIENTE='M12 6.2c-1.4-1.2-2.8-2.7-5-2.7c-2.8 0-4.5 2.2-4.5 5c0 2.4 1.2 3.7 1.9 5.9c.7 2.3 .7 6.6 2.9 6.6c2.4 0 1.7-5.5 4.7-5.5s2.3 5.5 4.7 5.5c2.2 0 2.2-4.3 2.9-6.6c.7-2.2 1.9-3.5 1.9-5.9c0-2.8-1.7-5-4.5-5c-2.2 0-3.6 1.5-5 2.7Z'
esc=lambda d,k,x,y:re.sub(r'^M([\d.]+) ([\d.]+)',lambda m:f'M{float(m[1])*k+x:.2f} {float(m[2])*k+y:.2f}',d[:7])+re.sub(r'-?\d*\.?\d+',lambda m:f'{float(m[0])*k:.2f} ',d[7:])
# objeto único: [trazos], relleno suave (contorno cerrado)
UNO={'expediente':(['M6 3H4.5V9a5 5 0 0 0 10 0V3H13','M9.5 14v2.5a4.75 4.75 0 0 0 9.5 0V15','M19 10a2.5 2.5 0 1 0 0 5a2.5 2.5 0 0 0 0-5Z'],'M4.5 3h10V9a5 5 0 0 1-10 0Z'),
'agenda':(['M6 4.5h12a3 3 0 0 1 3 3V18a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V7.5a3 3 0 0 1 3-3Z','M8 2.5v4M16 2.5v4','M3 10.5h18','M7.5 15.75h.01M12 15.75h4.5'],'M3 10.5h18V18a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3Z'),
'compras':(['M6.2 8h11.6a1.5 1.5 0 0 1 1.5 1.35l.95 9.4A2 2 0 0 1 18.3 21H5.7a2 2 0 0 1-1.95-2.25l.95-9.4A1.5 1.5 0 0 1 6.2 8Z','M8 12V6.5a4 4 0 0 1 8 0V12'],'M6.2 8h11.6a1.5 1.5 0 0 1 1.5 1.35l.95 9.4A2 2 0 0 1 18.3 21H5.7a2 2 0 0 1-1.95-2.25l.95-9.4A1.5 1.5 0 0 1 6.2 8Z'),
'farmacia':(['M6 2.5h12a1.5 1.5 0 0 1 1.5 1.5v1.5a1.5 1.5 0 0 1-1.5 1.5H6a1.5 1.5 0 0 1-1.5-1.5V4A1.5 1.5 0 0 1 6 2.5Z','M6 7v11.5a3 3 0 0 0 3 3h6a3 3 0 0 0 3-3V7','M12 11.25v5.5M9.25 14h5.5'],'M6 7h12v11.5a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3Z'),
'impulsa':(['M17 4v13.5L9 14.5H5.5A2.5 2.5 0 0 1 3 12V9.5A2.5 2.5 0 0 1 5.5 7H9Z','M6.75 14.5l1.3 5.2a1 1 0 0 0 1 .8h1.2a1 1 0 0 0 1-1.25L10.25 15','M20.25 8.5a3.5 3.5 0 0 1 0 4.5'],'M17 4v13.5L9 14.5H5.5A2.5 2.5 0 0 1 3 12V9.5A2.5 2.5 0 0 1 5.5 7H9Z'),
'grupos':(['M7 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16','M7 11H5a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-6a2 2 0 0 0-2-2h-2','M12 6.75v4M10 8.75h4','M12 21v-4'],'M7 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16Z'),
'dental':([DIENTE],DIENTE)}
# objeto + una pieza turquesa: ([trazos azules], [trazos turquesa])
DOS={'expediente':(['M3 6.5a2 2 0 0 1 2-2h4l2.5 2.75H19a2 2 0 0 1 2 2V18a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2Z'],['M12 10a1.6 1.6 0 1 0 0 3.2a1.6 1.6 0 0 0 0-3.2Z','M8.5 17.2a3.5 1.8 0 0 1 7 0']),
'agenda':(['M21 11V7a2.5 2.5 0 0 0-2.5-2.5h-13A2.5 2.5 0 0 0 3 7v11a2.5 2.5 0 0 0 2.5 2.5H10.5','M8 2.5v4M16 2.5v4','M3 10h9.5'],['M13 18.6c1-.8 1.3-1.7 1.3-3.1a2.95 2.95 0 0 1 5.9 0c0 1.4 .3 2.3 1.3 3.1Z','M16.5 21.25h1.5']),
'compras':([UNO['compras'][0][0],'M8 11.5V6.5a4 4 0 0 1 8 0V11.5'],['M8.5 15h7M8.5 18h4']),
'farmacia':(['M19 9.5V5.5A2.5 2.5 0 0 0 16.5 3h-9A2.5 2.5 0 0 0 5 5.5v13A2.5 2.5 0 0 0 7.5 21H9.5','M9 7.5h6M9 11.5h3'],['M13 17.6l3.6-3.6a2.3 2.3 0 0 1 3.25 3.25l-3.6 3.6A2.3 2.3 0 0 1 13 17.6Z','M14.8 15.8l3.25 3.25']),
'impulsa':(['M14.5 4.5v13L7.5 14.5H5A2.5 2.5 0 0 1 2.5 12V10A2.5 2.5 0 0 1 5 7.5H7.5Z','M5.75 14.5l1.2 5a1 1 0 0 0 1 .8h.9a1 1 0 0 0 1-1.25L9 15.25'],['M18 11h3.25','M17.5 6.5l2.5-1.6','M17.5 15.5l2.5 1.6']),
'grupos':(['M11 20.75H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v3.5','M7 7.5h3M7 11.5h2M7 15.5h1.5'],['M16.75 11.25a2.25 2.25 0 1 0 0 4.5a2.25 2.25 0 0 0 0-4.5Z','M12.5 21a4.25 2.5 0 0 1 8.5 0']),
'dental':([esc(DIENTE,.8,.2,4.4)],['M19.25 2c.3 1.9 .6 2.2 2.5 2.5c-1.9 .3-2.2 .6-2.5 2.5c-.3-1.9-.6-2.2-2.5-2.5c1.9-.3 2.2-.6 2.5-2.5Z'])}
lim=lambda d:re.sub(r'(\.\d*?)0+(?=\D|$)',lambda m:m[1] if m[1]!='.' else '',d)
UNO={k:([lim(x) for x in a],lim(b)) for k,(a,b) in UNO.items()};DOS={k:([lim(x) for x in a],[lim(x) for x in b]) for k,(a,b) in DOS.items()}
def picto(f,k,w):
    i=f'picto-{k}-{f}';p=lambda d,c='':f'<path{f" class={chr(34)}{i}__{c}{chr(34)}" if c else ""} d="{d}"/>'
    if f=='b': c=''.join(map(p,DOS[k][0]))+''.join(p(d,'acento') for d in DOS[k][1]);s=f'.{i}__acento{{stroke:var(--picto-accent,currentColor)}}'
    elif f=='c': c=p(UNO[k][1],'suave')+''.join(map(p,UNO[k][0]));s=f'.{i}__suave{{fill:var(--picto-accent,none);stroke:none;transform:translate(1.25px,1.25px)}}'
    else: c=''.join(map(p,UNO[k][0]));s=''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" class="picto-icon {i}" aria-hidden="true"><style>.{i}{{stroke-width:var(--picto-stroke,{w})}}{s}</style>{c}</svg>'
W={'a':2,'b':1.5,'c':1.5}
def sello(f,k):  # versión con color fijo, para usar como imagen
    s=picto(f,k,W[f]).replace('currentColor','#F8FAFD' if f=='a' else AZ).replace('var(--picto-accent,none)',PAL).replace(f'var(--picto-accent,{AZ})',TE)
    if f!='a': return s
    s=s.replace('<svg ','<svg x="15" y="15" width="70" height="70" ')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" aria-hidden="true"><defs>{g.grad("g",g.APPS)}</defs><path d="{g.fu.CU}" fill="url(#g)"/>{s}</svg>'
u=lambda s:'data:image/svg+xml;base64,'+base64.b64encode(s.encode()).decode()
if __name__=='__main__':
    for x in('svg','sellos'): os.makedirs(f'{D}/{x}',exist_ok=True)
    for f in 'abc':
        for k in UNO: open(f'{D}/svg/{f}-{k}.svg','w').write(picto(f,k,W[f]));open(f'{D}/sellos/{f}-{k}.svg','w').write(sello(f,k))
    if os.path.exists(D+'/plantilla.html'): open(D+'/propuesta.html','w').write(open(D+'/plantilla.html').read().replace('/*DATOS*/',f'const MA="{u(g.madre())}",G='+json.dumps({f:{k:u(sello(f,k)) for k in UNO} for f in 'abc'})+';'))
