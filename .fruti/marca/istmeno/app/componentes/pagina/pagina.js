// Utilidades de las páginas de trabajo
const $=s=>document.querySelector(s);
const S=p=>`<svg class="i" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;
const TONO={error:S('<circle cx="8" cy="8" r="6.5"/><path d="M8 4.8v3.8M8 11.2v.1"/>'),aviso:S('<circle cx="8" cy="8" r="6.5"/><path d="M8 4.500V8l2.3 1.5"/>'),info:S('<path d="M3 8h10M9 4l4 4-4 4"/>'),hecho:S('<path d="m3.5 8.5 3 3 6-7"/>')};
// Cuánto baja el disco (en unidades del dibujo) para que el cobre a la vista sea 0, 10, 20… 100 % del total
const BAJA=[42.9,32.5,26.9,22.6,19.0,15.7,12.5,9.4,6.3,3.2,0.0],baja=n=>{const k=Math.min(9,Math.floor(n*10)),r=n*10-k;return BAJA[k]+(BAJA[k+1]-BAJA[k])*r};
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let tn;function nota(t){clearTimeout(tn);$('.nota').textContent=t;tn=setTimeout(()=>$('.nota').textContent='',3500)}
function avance(n){const r=document.documentElement.style;r.setProperty('--nivel',n);r.setProperty('--baja',baja(n))}
