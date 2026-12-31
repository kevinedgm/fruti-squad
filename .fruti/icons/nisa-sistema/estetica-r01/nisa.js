// Nisa Nabani · comportamiento mínimo del marco. Opcional: sin este archivo la estética se ve igual en computadora.
(() => {
  const app = document.querySelector('.nn-app'), cab = document.querySelector('.nn-cab'), barra = document.querySelector('.nn-barra');
  if (!app) return;
  // Barra fija: aparece cuando el header sale de la pantalla
  const ver = () => barra && cab && barra.classList.toggle('visible', cab.getBoundingClientRect().bottom < 56);
  addEventListener('scroll', ver, { passive: true }); addEventListener('resize', ver); ver();
  // Menú en celular: [data-nn-menu] lo abre; X, Esc, tocar fuera o elegir lo cierran
  const menu = app.querySelector('.nn-menu'); let origen;
  const cierra = () => { app.classList.remove('menu-abierto'); origen?.focus(); };
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-nn-menu]'), v = e.target.closest('[data-nn-ventana]');
    if (b) { origen = b; app.classList.add('menu-abierto'); menu.querySelector('a,button').focus(); }
    else if (app.classList.contains('menu-abierto') && (!menu.contains(e.target) || e.target.closest('a,[data-nn-cierra]'))) cierra();
    if (v) document.getElementById(v.dataset.nnVentana).showModal();       // Esc y el foco los resuelve <dialog>
    if (e.target.closest('dialog [data-nn-cierra]')) e.target.closest('dialog').close();
  });
  addEventListener('keydown', e => { if (e.key === 'Escape' && app.classList.contains('menu-abierto')) cierra(); });
})();
