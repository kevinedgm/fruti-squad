# Iconos de la app: rejilla 24, trazo 2, puntas redondas. Siempre acompañan una etiqueta visible, por eso van ocultos.
# agave, horno, molino y tina vienen de .fruti/icons/pulz-iconos (sin animación). Los demás son provisionales: falta pasarlos por Picto.
D={
'inicio':'<path d="M3.5 11 12 4l8.5 7"/><path d="M5.5 9.500V20h13V9.5"/><path d="M10 20v-5.500h4V20"/>',
'agave':'<path d="M3 21H21"/><path d="M4.5 21L2.5 14L7.5 18L5.5 6L10 14.5L12 2.5L14 14.5L18.5 6L16.5 18L21.5 14L19.5 21"/>',
'horno':'<path d="M2 11.5H22"/><path d="M4.5 11.5L9.5 21H14.5L19.5 11.5"/><path d="M5.5 11.5C5.5 2.5 18.5 2.5 18.5 11.5"/><path d="M12 19c-1.4-1-1.4-2.9 0-4c1.4 1.1 1.4 3 0 4z"/>',
'molino':'<path d="M2 21H22"/><path d="M5 7V21"/><path d="M5 15H9"/><path d="M19 15H22"/><circle cx="14" cy="15" r="5"/><circle cx="14" cy="15" r="2"/>',
'tina':'<ellipse cx="12" cy="9.8" rx="8" ry="2.2"/><path d="M4 9.8 3.3 17.2q-.25 2.2 2 2.9Q12 21.9 18.7 20.1q2.25-.7 2-2.9L20 9.8"/><g fill="currentColor" stroke="none"><circle cx="8.8" cy="4" r="1.15"/><circle cx="13.2" cy="3" r="1"/><circle cx="17" cy="4.4" r=".85"/></g>',
'alambique':'<path d="M2 21h11"/><path d="M4 21c-2.3-4.5-.8-9 3.5-9s5.8 4.5 3.5 9"/><path d="M7.5 12V7.500a3.5 3.5 0 0 1 6.3-2.100L18.5 12"/><path d="M15.5 12h6.500v9h-6.500z"/>',
'botella':'<path d="M9.5 2.500h5"/><path d="M10.5 2.500v5C10.5 9.5 7 10 7 13.500V19a2.5 2.5 0 0 0 2.5 2.500h5A2.5 2.5 0 0 0 17 19v-5.500c0-3.5-3.5-4-3.5-6v-5"/><path d="M7 15h10"/>',
'medir':'<path d="M7 2.500h10"/><path d="M8.5 2.500V18a3.5 3.5 0 0 0 7 0V2.5"/><path d="M8.5 13h7"/><path d="M12.5 6h3"/><path d="M12.5 9.500h3"/>',
'mas':'<g fill="currentColor" stroke="none"><circle cx="5" cy="12" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="12" r="2"/></g>'}
def icono(n,c='ico'): return f'<svg class="{c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{D[n]}</svg>'
