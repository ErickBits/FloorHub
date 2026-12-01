// Marca de Alza: un tigre rugiendo cuya boca abierta forma la "A" (los dientes son el
// travesaño). Trae su propio fondo, así que .brand-mark solo le da tamaño y sombra.
export function Logo({ size = 30 }) {
  return (
    <svg className="icon" width={size} height={size} viewBox="0 0 64 64" aria-hidden="true">
      <defs>
        <linearGradient id="alza-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#3a1d13" /><stop offset="1" stopColor="#1c0f0a" /></linearGradient>
        <linearGradient id="alza-fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FB923C" /><stop offset="1" stopColor="#EA580C" /></linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#alza-bg)" />
      {/* orejas */}
      <path d="M9 24 12.5 8.5a1.5 1.5 0 0 1 2.4-.9L26 15Z" fill="url(#alza-fur)" />
      <path d="M55 24 51.5 8.5a1.5 1.5 0 0 0-2.4-.9L38 15Z" fill="url(#alza-fur)" />
      <path d="M13 20 15 11.5 21.5 16Z M51 20 49 11.5 42.5 16Z" fill="#1c0f0a" />
      {/* cabeza con melena en las mejillas */}
      <path d="M32 11c6 0 11 1.5 15 4.5 4 3 6.5 7 7.5 12L60 33l-5.2 2.4L58.5 41l-6.3 1.2C50 50 42 57 32 58c-10-1-18-8-20.2-15.8L5.5 41l3.7-5.6L4 33l5.5-5.5c1-5 3.5-9 7.5-12C21 12.5 26 11 32 11Z" fill="url(#alza-fur)" />
      {/* rayas */}
      <g fill="#1c0f0a">
        <path d="M30.3 11.1h3.4L32 18Z" />
        <path d="M23.5 12.6 27 12l-.6 6.5Z M40.5 12.6 37 12l.6 6.5Z" />
        <path d="M5.5 31.5l11 2.2-10 2.3Z M58.5 31.5l-11 2.2 10 2.3Z" />
        <path d="M8 39.5l9 .3-7.5 3.4Z M56 39.5l-9 .3 7.5 3.4Z" />
        <path d="M11.5 24.5 18 27l-7 .8Z M52.5 24.5 46 27l7 .8Z" />
      </g>
      {/* ojos fieros */}
      <path d="M17.5 24.5 28 28.5 26 31c-3.5.3-6.5-1.7-8.5-6.5Z" fill="#FDE047" />
      <path d="M46.5 24.5 36 28.5 38 31c3.5.3 6.5-1.7 8.5-6.5Z" fill="#FDE047" />
      <path d="M23 27.6h2.2l-.2 3h-1.8Z M41 27.6h-2.2l.2 3h1.8Z" fill="#1c0f0a" />
      <path d="M16.5 23 29 27.5 28.4 29 16 24.5Z M47.5 23 35 27.5l.6 1.5L48 24.5Z" fill="#1c0f0a" />
      {/* hocico */}
      <path d="M32 29.5c3.6 0 6.2 2 9.8 3.6 4.7 2.1 7 5.8 6.4 10-.8 6.4-7.3 12.6-16.2 13.1-8.9-.5-15.4-6.7-16.2-13.1-.6-4.2 1.7-7.9 6.4-10 3.6-1.6 6.2-3.6 9.8-3.6Z" fill="#FFF3E6" />
      {/* boca rugiendo en forma de A: el travesaño es la fila de dientes */}
      <path d="M32 35.6 43.2 53.4c.4.8-.1 1.6-1 1.6H21.8c-.9 0-1.4-.8-1-1.6Z" fill="#5B1010" stroke="#5B1010" strokeWidth="1.6" strokeLinejoin="round" />
      <path d="M24.4 46h15.2l1.7 3H22.7Z" fill="#FFFFFF" />
      <path d="M25.3 46l1.4-4.6 1.6 4.6Z M38.7 46l-1.4-4.6-1.6 4.6Z" fill="#FFFFFF" />
      <path d="M23.4 52.6h17.2l.9 1.6H22.5Z" fill="#FB7185" />
      {/* nariz */}
      <path d="M28.4 29.6h7.2c.8 0 1.2.9.7 1.5l-3.3 3.3a1.4 1.4 0 0 1-2 0l-3.3-3.3c-.5-.6-.1-1.5.7-1.5Z" fill="#2a1610" />
    </svg>
  );
}
