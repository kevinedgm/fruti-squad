# Header de las ventanas · Nisa Nabani · r03 (aprobado). Una sola fuente para ../cargas-overlays-r02 y ../bitacora-r03.
# placa('secciones-r01','file-check') → placa blanca con el ícono. CSS va al final de los estilos; JS reduce el header al desplazar.
# Estructura: .ca > .pl + div(h2 + .lin) + .x   ·   .cu > .ho   ·   .pi        (en nisa.css: nn-vh, nn-placa, nn-linea, nn-vc, nn-hoja, nn-vp)
import os,base64
A=os.path.dirname(os.path.abspath(__file__))
def placa(carpeta,nombre): return '<span class="pl"><img src="data:image/svg+xml;base64,'+base64.b64encode(open(f'{A}/../{carpeta}/svg/{nombre}.svg','rb').read()).decode()+'" alt=""></span>'
CSS='''
dialog:has(.ca),.bi:has(.ca){background:#F2F4F8;overflow:hidden;container-type:inline-size}
.ca{position:relative;isolation:isolate;flex:none;display:flex;align-items:center;gap:20px;min-height:136px;padding:32px 68px 28px 32px;color:#fff;--a:#021C52;--b:#0A3690}.ca.pe{--a:#5E0F09;--b:#9C2017}.ca:not(:has(.x)){padding-right:32px}
.ca::before{content:"";position:absolute;z-index:-1;inset:0 0 -180px;background:linear-gradient(100deg,var(--a),var(--b));--m:linear-gradient(to top,transparent,rgba(0,0,0,.05) 25px,rgba(0,0,0,.2) 58px,rgba(0,0,0,.5) 99px,rgba(0,0,0,.8) 137px,rgba(0,0,0,.95) 162px,#000 180px);-webkit-mask:var(--m);mask:var(--m)}
.ca .pl{flex:none;width:64px;height:64px;border-radius:18px;background:#fff;color:#052A76;display:grid;place-items:center}.ca .pl img{width:50px;height:50px;display:block}.ca>div{min-width:0}
.ca h2{margin:0;color:#fff;font:600 26px/32px Poppins,system-ui,sans-serif;outline:0;text-wrap:balance;overflow-wrap:anywhere}.ca .lin{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;margin-top:6px}.ca .lin b{font:500 17px/26px "Google Sans Code",ui-monospace,monospace;color:#fff}
.ca .x{position:absolute;right:14px;top:14px;color:#fff}.ca .x:hover{background:rgba(255,255,255,.16);color:#fff}.ca :focus-visible{outline-color:#fff;outline-offset:-3px}
.ca~.cu{position:relative;display:block;padding:0 20px 8px}.ho{background:#fff;border-radius:18px;padding:28px;box-shadow:0 1px 2px rgba(5,42,118,.05),0 6px 16px rgba(5,42,118,.05);display:grid;gap:28px;grid-template-columns:minmax(0,1fr)}.ho .doc{font-size:14px;line-height:20px;color:#535B70}.ho .clave{font-weight:600;color:#8F1A11}
.ca~.pi{position:relative;border:0;border-radius:0;background:none;padding:16px 20px 20px}
@container(max-width:599px){.ca{gap:16px;min-height:116px;padding:26px 60px 24px 20px}.ca:not(:has(.x)){padding-right:20px}.ca h2{font-size:22px;line-height:28px}.ca .pl{width:56px;height:56px;border-radius:16px}.ca .pl img{width:44px;height:44px}.ca~.cu{padding-inline:12px}.ho{padding:24px 20px;gap:24px}.ca~.pi{padding:16px 12px max(20px,env(safe-area-inset-bottom))}.ca~.pi .b{flex:1 1 auto;padding-inline:12px}}
.ca.min{min-height:72px;padding-block:12px}.ca.min::before{bottom:0;-webkit-mask:none;mask:none}.ca.min .pl{width:44px;height:44px;border-radius:12px}.ca.min .pl img{width:36px;height:36px}.ca.min>div{display:flex;align-items:center;gap:14px}.ca.min h2{min-width:0;font-size:18px;line-height:24px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ca.min .lin{flex:none;margin:0}.ca.min .lin>:not(b){display:none}.ca.min~.cu{padding-top:12px}
dialog[open] .pl{animation:sube1 .5s var(--sale) backwards}@keyframes sube1{from{transform:translateY(34px);opacity:0}}
@media(prefers-reduced-motion:reduce){.pl{animation:none!important}}@media(forced-colors:active){.ca::before{display:none}}
'''
JS='''// El header se reduce al desplazar, solo si sobra contenido de verdad: así no rebota entre los dos tamaños
document.addEventListener('scroll',e=>{const c=e.target,h=c.matches?.('.cu')&&c.parentNode.querySelector('.ca');if(!h)return;if(!h.classList.contains('min')){if(c.scrollTop>28&&c.scrollHeight-c.clientHeight>170)h.classList.add('min')}else if(c.scrollTop<2)h.classList.remove('min')},true);
'''
