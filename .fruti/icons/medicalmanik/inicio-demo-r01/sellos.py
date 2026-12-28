# Tres sellos nuevos para la pantalla de inicio: dental, prevent, suscripciones. Aprobados 2026-12-28; ../final/gen.py arma el cuadro, la silueta y los PNG.
# Misma regla que ../final: silueta del objeto en un solo azul, un corte adentro, cuadro de luz. Uso: python3 sellos.py → svg/
import os
D=os.path.dirname(os.path.abspath(__file__)); AZ='#234899'
P={ # título, silueta, cortes (trazo 12), caja
 'dental':('DentalManik','M50 10 C42 10 36 0 22 0 C8 0 0 12 0 29 C0 47 10 53 13 70 C15 84 17 100 27 100 C39 100 34 67 50 67 C66 67 61 100 73 100 C83 100 85 84 87 70 C90 53 100 47 100 29 C100 12 92 0 78 0 C64 0 58 10 50 10 Z','M18 36 C18 26 22 20 31 19',(0,0,100,100)),
 'prevent':('ManikPrevent','M45 91 C18 70 0 52 0 28 C0 11 12 0 27 0 C37 0 45 5 50 13 C55 5 63 0 73 0 C88 0 100 11 100 28 C100 52 82 70 55 91 C52 93.5 48 93.5 45 91 Z','M50 25 V59 M33 42 H67',(0,0,100,93)),
 'suscripciones':('Mis suscripciones','M17 0 H83 A17 17 0 0 1 100 17 V63 A17 17 0 0 1 83 80 H17 A17 17 0 0 1 0 63 V17 A17 17 0 0 1 17 0 Z','M-10 26 H110 M22 57 H42',(0,0,100,80)),
 'medicalmanik':None}
def cuadro(k,t,c,caja):
    e=.265;x0,y0,x1,y1=caja
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46" role="img" aria-label="{t}"><title>{t}</title><defs><radialGradient id="luz-{k}" cx=".76" cy=".2" r=".375"><stop offset="0" stop-color="#3ECEDD" stop-opacity=".25"/><stop offset="1" stop-color="#3ECEDD" stop-opacity="0"/></radialGradient></defs>'
     f'<rect width="46" height="46" rx="13" fill="#fff"/><rect width="46" height="46" rx="13" fill="#23439C" fill-opacity=".1"/><rect width="46" height="46" rx="13" fill="url(#luz-{k})"/><rect x=".5" y=".5" width="45" height="45" rx="12.5" fill="none" stroke="#23439C" stroke-opacity=".1"/>'
     f'<g transform="translate({23-e*(x0+x1)/2:.2f} {23-e*(y0+y1)/2:.2f}) scale({e})">{c}</g></svg>')
if __name__=='__main__':
    for k,v in P.items():
        if v:
            t,d,l,caja=v
            c=f'<defs><mask id="m-{k}" maskUnits="userSpaceOnUse" x="-8" y="-18" width="126" height="126"><rect x="-8" y="-18" width="126" height="126" fill="#fff"/><path d="{l}" fill="none" stroke="#000" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></mask></defs><path mask="url(#m-{k})" d="{d}" fill="{AZ}"/>'
            c=c.replace(f'fill="{AZ}"','fill="currentColor"'); open(f'{D}/svg/{k}-1tinta.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -18 126 126" role="img" aria-label="{t}"><title>{t}</title>{c}</svg>')
        else:  # sello madre sin cambio, puesto en el mismo cuadro
            t='MedicalManik';s=open(D+'/../final/svg/medicalmanik.svg').read();c=s[s.index('</title>')+8:-6];caja=(0,0,100,100)
            open(f'{D}/svg/{k}.svg','w').write(cuadro(k,t,c,caja))
