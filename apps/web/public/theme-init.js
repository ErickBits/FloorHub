// Aplica el tema guardado antes del primer pintado para evitar un destello del tema contrario.
// Va en un archivo aparte porque la CSP de Nginx no permite scripts en línea.
(function () {
  var theme = null;
  try { theme = localStorage.getItem('floorhub.theme'); } catch { /* almacenamiento bloqueado */ }
  if (theme !== 'light' && theme !== 'dark') {
    theme = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  document.documentElement.dataset.theme = theme;
})();
