import { useCallback, useState } from 'react';

const THEME_KEY = 'floorhub.theme';

// El tema inicial lo fija public/theme-init.js; aquí solo se alterna y se recuerda.
export function useTheme() {
  const [theme, setTheme] = useState(() => document.documentElement.dataset.theme || 'light');

  const toggle = useCallback(() => {
    setTheme((current) => {
      const next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.dataset.theme = next;
      try {
        localStorage.setItem(THEME_KEY, next);
      } catch {
        // Sin almacenamiento el tema dura lo que dure la pestaña.
      }
      return next;
    });
  }, []);

  return { theme, toggle };
}
