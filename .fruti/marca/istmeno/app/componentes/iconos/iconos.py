# Iconos de la app: rejilla 24, trazo 2, puntas redondas. Siempre acompañan una etiqueta visible, por eso van ocultos.
# agave y tina vienen de .fruti/icons/pulz-iconos (sin animación). horno (fuego en el hoyo), molino (piedra con su eje) y alambique
# (olla, cuello y gota) se redibujaron tras la auditoría mango-r01. inicio, medir, botella y mas siguen provisionales.
D={
'inicio':'<path d="M3.5 11 12 4l8.5 7"/><path d="M5.5 9.500V20h13V9.5"/><path d="M10 20v-5.500h4V20"/>',
'agave':'<path d="M3 21H21"/><path d="M4.5 21L2.5 14L7.5 18L5.5 6L10 14.5L12 2.5L14 14.5L18.5 6L16.5 18L21.5 14L19.5 21"/>',
'horno':'<path d="M2 13h3l3 8h8l3-8h3"/><path d="M12 17c-2.8 0-4.5-1.9-4.5-4.3C7.5 9.5 11 8 11 3c3.5 2 5.5 5.5 5.5 9.3 0 2.8-1.7 4.7-4.5 4.7z"/>',
'molino':'<path d="M2 21h20"/><path d="M7 3.5h5c2.8 0 5 3.9 5 8.7S14.8 21 12 21"/><ellipse cx="7" cy="12.25" rx="4.5" ry="8.75"/><path d="M7 12.2h.01"/><path d="M17 12h5"/>',
'tina':'<ellipse cx="12" cy="9.8" rx="8" ry="2.2"/><path d="M4 9.8 3.3 17.2q-.25 2.2 2 2.9Q12 21.9 18.7 20.1q2.25-.7 2-2.9L20 9.8"/><g fill="currentColor" stroke="none"><circle cx="8.8" cy="4" r="1.15"/><circle cx="13.2" cy="3" r="1"/><circle cx="17" cy="4.4" r=".85"/></g>',
'alambique':'<path d="M5 21c-3-3.5-2.5-9 2.5-9.5h2c5 .5 5.5 6 2.5 9.5z"/><path d="M8.5 11.5V7c0-4 4.5-5 7-2l5 6"/><path d="M20.5 14.8c-1.2 1.7-1.9 2.500-1.9 3.400a1.9 1.9 0 0 0 3.800 0c0-.9-.7-1.7-1.9-3.400z" fill="currentColor" stroke="none"/>',
'botella':'<path d="M9.5 2.500h5"/><path d="M10.5 2.500v5C10.5 9.5 7 10 7 13.500V19a2.5 2.5 0 0 0 2.5 2.500h5A2.5 2.5 0 0 0 17 19v-5.500c0-3.5-3.5-4-3.5-6v-5"/><path d="M7 15h10"/>',
'medir':'<path d="M7 2.500h10"/><path d="M8.5 2.500V18a3.5 3.5 0 0 0 7 0V2.5"/><path d="M8.5 13h7"/><path d="M12.5 6h3"/><path d="M12.5 9.500h3"/>',
'mas':'<g fill="currentColor" stroke="none"><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/></g>'}
def icono(n,c='ico'): return f'<svg class="{c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{D[n]}</svg>'
