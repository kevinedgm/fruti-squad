# Avatar «equipo» para personal sin bata (asistentes, administración). Propuesta 2026-12-28. Uso: python3 avatar.py → svg/
import os,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/../avatares-r01');import gen as G
AZ,CI=G.AZ,G.CI
def figura(n,mini):
    w=3 if mini else 2.4
    s=f'<path d="M60 13 C42 13 34 26 34 44 C34 54 34 60 37 66 C39 69 43 70 47 69 L73 69 C77 70 81 69 83 66 C86 60 86 54 86 44 C86 26 78 13 60 13 Z" fill="{AZ}"/>'  # melena corta
    s+=f'<path d="M51 58 H69 V82 L60 92 L51 82 Z" fill="{G.SOMBRA}"/><path d="M8 170 V122 C8 100 20 90 36 85 L50 79 L60 92 L70 79 L84 85 C100 90 112 100 112 122 V170 Z" fill="{CI}"/>'
    s+=f'<path d="M50 77 L42 87 L52 98 L60 90 L68 98 L78 87 L70 77 L60 90 Z" fill="#fff" stroke="{AZ}" stroke-width="{w}" stroke-linejoin="round"/>'
    if not mini: s+=f'<g fill="none" stroke="{AZ}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M38 88 L50 122 M82 88 L70 122"/><rect x="48" y="122" width="24" height="30" rx="3" fill="#fff"/></g>'  # gafete
    return s+f'<path d="{G.CARA}" fill="{G.PIEL}"/><path d="M42 47 C41 32 48 19 60 19 C72 19 79 32 78 47 C75 42 73 38 71 32 C64 38 53 41 42 47 Z" fill="{AZ}"/>'
G.figura=figura;os.makedirs(D+'/svg',exist_ok=True)
for v in G.VAR: open(f'{D}/svg/equipo{v}.svg','w').write(G.svg('equipo',v))
