// Avatar de usuario de Nisa Nabani (final). avatar({figura, lentes, chico}) → SVG. Sin figura elegida: cofia. chico: encuadre cerrado para 32 px o menos.
(function(g){
const AZ='#24346A',LI='#C1D224',FO='#DCE3F3',PI='#B1BFE2',SO='#8C9CCB',W='#FFFFFF',GR='#6475AE';
const P=(d,c)=>`<path d="${d}" fill="${c}"/>`,C=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`,T=(d,c,w)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const corto='M38.5 52 C33 24 46 15 62 16 C81 15 88 30 81.5 52 C80.5 43 78 38 73 34.5 C63 39 51 38 45 35 C41 40 39.5 45 38.5 52 Z',gorro='M38.5 50 C35 26 46 17 60 17 C74 17 85 26 81.5 50 C78 39 71 32.5 60 32 C49 32.5 42 39 38.5 50 Z';
const PE={
 corto:['Corto','',P(corto,AZ)],
 largo:['Largo',P('M31 88 C26 40 35 14 60 14 C85 14 94 40 89 88 C83 93 75 93 70 89 H50 C45 93 37 93 31 88 Z',AZ),P('M38.5 52 C40 36 51 30 67 26 C70 35 77 41 81.5 52 C87 28 76 15 60 15 C44 15 33 28 38.5 52 Z',AZ)],
 chongo:['Chongo',C(60,13,10.5,AZ),P(gorro,AZ)],
 coleta:['Coleta',P('M74 22 C99 16 107 46 96 80 C87 76 88 52 77 42 Z',AZ),P('M38.5 50 C35 26 46 17 60 17 C76 17 85 27 81.5 50 C79 40 74 35 68 31 C58 36 45 38 38.5 50 Z',AZ)],
 rizado:['Rizado',[[37,50,10],[39,36,12],[49,23,12.5],[64,19,13],[78,27,12.5],[84,42,11.5],[84,56,9],[36,62,8]].map(a=>C(...a,AZ)).join(''),[[46,33,8],[57,29,8.5],[69,31,8.5],[78,38,6.5]].map(a=>C(...a,AZ)).join('')],
 barba:['Barba','',P(corto,AZ)+P('M39.5 52 C41 61 45 63 51 60.5 C57 58 63 58 69 60.5 C75 63 79 61 80.5 52 C83 70 75 81 60 81 C45 81 37 70 39.5 52 Z',AZ)],
 cano:['Canas','',P(corto,GR)],
 cofia:['Cofia','',P('M36.5 43 C32 15 47 9 60 9 C73 9 88 15 83.5 43 C70 37 50 37 36.5 43 Z',AZ)+T('M38 41.5 C51 36 69 36 82 41.5',LI,4.6)]};
const lentes=['M43 47 H57 V53 A6 6 0 0 1 51 59 H49 A6 6 0 0 1 43 53 Z','M63 47 H77 V53 A6 6 0 0 1 71 59 H69 A6 6 0 0 1 63 53 Z'].map(d=>`<path d="${d}" fill="#EDF1FA" stroke="${AZ}" stroke-width="3" stroke-linejoin="round"/>`).join('')+T('M57 50 H63 M43 49 L39 48 M77 49 L81 48',AZ,3);
const persona=(p,l)=>{const [,a,b]=PE[p];return a+P('M48 84 L60 124 L72 84 Z',LI)+P('M10 126 C10 101 25 91 45 86 L60 126 Z M110 126 C110 101 95 91 75 86 L60 126 Z',W)+P('M50.5 66 H69.5 V86 L60 98 L50.5 86 Z',SO)+P('M46.5 83.5 L60 105 L53 116 L36.5 90 Z M73.5 83.5 L60 105 L67 116 L83.5 90 Z','#C3CEE9')+C(39.5,53,4.3,PI)+C(80.5,53,4.3,PI)+`<ellipse cx="60" cy="50" rx="20.5" ry="25" fill="${PI}"/>`+b+(l?lentes:'')};
let id=0;const avatar=(o={})=>{const i='av'+(o.id||++id),z=o.chico?' transform="translate(60 53) scale(1.32) translate(-60 -46)"':'';return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" aria-hidden="true"><clipPath id="${i}"><circle cx="60" cy="60" r="60"/></clipPath><g clip-path="url(#${i})"><rect width="120" height="120" fill="${FO}"/><g${z}>${persona(PE[o.figura]?o.figura:'cofia',o.lentes)}</g></g><circle cx="60" cy="60" r="${o.chico?57.5:58.5}" fill="none" stroke="${PI}" stroke-width="${o.chico?5:3}"/></svg>`};
Object.assign(avatar,{FIGURAS:Object.fromEntries(Object.entries(PE).map(([k,v])=>[k,v[0]]))});if(typeof module!=='undefined')module.exports=avatar;else g.avatar=avatar;
})(typeof window!=='undefined'?window:globalThis);
