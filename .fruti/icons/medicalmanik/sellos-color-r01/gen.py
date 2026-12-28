# Sellos · color r01 (2026-12-28): un solo color de marca para todos. Siluetas y dibujos de ../sellos-i-r02/svg sin cambio.
# Uso: python3 gen.py → svg/<1..5>-<producto>.svg y contrastes. La «luz» es la receta CSS del usuario pasada a SVG.
import os, re, json
D = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(D, '../sellos-i-r02')  # respaldo con color por producto
T = {k.lower().replace('ó','o'): v['hex'] for k, v in json.load(open(F+'/tema-colores.json'))['productos'].items()}
ORDEN = ['expediente','agenda','compras','farmacia','impulsa','grupos','administracion']
AZ, CI, PAPEL = '#234899', '#3ECEDD', '#F6F8FC'
# caja real de cada silueta (x0, y0, x1, y1) para centrarla en el cuadro
CAJA = {'expediente':(0,-12,100,100),'agenda':(0,-15,100,100),'compras':(0,0,100,100),'farmacia':(0,-12,112,100),'impulsa':(0,-9,109,100),'grupos':(0,-12,112,100),'administracion':(0,-12,108,100)}
# circle at 76% 20%, transparente a 34% del radio a la esquina más lejana (1.103 del lado) = .375 del lado
def luz(i, a): return f'<radialGradient id="{i}" cx=".76" cy=".2" r="{a[1]}"><stop offset="0" stop-color="{CI}" stop-opacity="{a[0]}"/><stop offset="1" stop-color="{CI}" stop-opacity="0"/></radialGradient>'
def partes(k):
    s = open(f'{F}/svg/{k}.svg').read()
    return re.search(r'<title>.*?</title>', s)[0], s[s.index('</title>')+8:-6]
def suelto(t, c): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -18 126 126" role="img">{t}{c}</svg>'
def cuerpo(k):  # trazo del cuadro, para poner luz o borde encima
    return re.search(r'<clipPath id="c-[^"]*"><path d="([^"]+)"', partes(k)[1])[1]
def en_cuadro(k, fondo, borde, color, defs):
    t, _ = partes(k); s = open(f'{F}/svg/{k}-1tinta.svg').read(); c = s[s.index('</title>')+8:-6].replace('currentColor', color)
    e = .265; x0,y0,x1,y1 = CAJA[k]; x, y = 23-e*(x0+x1)/2, 23-e*(y0+y1)/2
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46" role="img">{t}<defs>{defs}</defs><rect width="46" height="46" rx="13" fill="{fondo}"/><rect width="46" height="46" rx="13" fill="url(#z)"/>{borde}<g transform="translate({x:.2f} {y:.2f}) scale({e})">{c}</g></svg>'
def p1(k): return en_cuadro(k, 'rgba(35,67,156,.1)', '<rect x=".5" y=".5" width="45" height="45" rx="12.5" fill="none" stroke="rgba(35,67,156,.1)"/>', AZ, luz('z',(.25,.375)))
def p2(k):
    t, c = partes(k); h = T[k]; b = cuerpo(k); c = c.replace(PAPEL, AZ)
    a = f'<path d="{b}" fill="{h}"/>'; assert c.count(a) == 1, k
    c = c.replace(a, f'<path d="{b}" fill="{AZ}" fill-opacity=".1"/><path d="{b}" fill="url(#z)"/><path clip-path="url(#c-{k})" d="{b}" fill="none" stroke="{AZ}" stroke-opacity=".55" stroke-width="7"/>')
    return suelto(t, f'<defs>{luz("z",(.45,.6))}</defs>' + c.replace(h, AZ))
def p3(k):
    t, c = partes(k); return suelto(t, c.replace(PAPEL, CI).replace(T[k], AZ))
def p4(k):
    t, c = partes(k); h = T[k]; b = cuerpo(k); a = f'<path d="{b}" fill="{h}"/>'
    c = c.replace(a, a + f'<path d="{b}" fill="url(#z)"/>')
    return suelto(t, f'<defs>{luz("z",(.6,.8))}</defs>' + c.replace(h, AZ))
def p5(k): return en_cuadro(k, AZ, '', PAPEL, luz('z',(.55,.62)))
def rgb(h): return [int(h[i:i+2],16) for i in (1,3,5)]
def mez(a, b, o): return [x*o+y*(1-o) for x, y in zip(a, b)]
def lum(c):
    c = [x/255 for x in c]; c = [x/12.92 if x <= .03928 else ((x+.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a, b): a, b = sorted((lum(a), lum(b)), reverse=True); return (a+.05)/(b+.05)
if __name__ == '__main__':
    for n, f in enumerate((p1,p2,p3,p4,p5), 1):
        for k in ORDEN: open(f'{D}/svg/{n}-{k}.svg','w').write(f(k))
    B = [255]*3; base = mez([35,67,156], B, .1); hot = mez(rgb(CI), base, .25)
    print('1 azul sobre fondo de luz, peor punto', round(min(cr(rgb(AZ),base), cr(rgb(AZ),hot)),2))
    print('2 azul sobre fondo de luz, peor punto', round(cr(rgb(AZ), mez(rgb(CI), mez(rgb(AZ),B,.1), .45)),2), '· borde contra blanco', round(cr(mez(rgb(AZ), mez(rgb(AZ),B,.1), .55),B),2))
    print('3 cian sobre azul', round(cr(rgb(CI),rgb(AZ)),2))
    print('4 blanco sobre el punto más claro', round(cr(rgb(PAPEL), mez(rgb(CI),rgb(AZ),.6)),2))
    print('5 blanco sobre el punto más claro', round(cr(rgb(PAPEL), mez(rgb(CI),rgb(AZ),.55)),2))
