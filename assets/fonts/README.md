# Fonts opcionals

Les fonts no estan incloses. El CSS utilitza Press Start 2P i Inter si estan instal·lades, amb alternatives de sistema. Per incorporar-les localment, descarrega les versions autoritzades dels projectes oficials (Press Start 2P: https://fonts.google.com/specimen/Press+Start+2P ; Inter: https://rsms.me/inter/), conserva els fitxers de llicència i afegeix regles `@font-face` amb rutes relatives des de `css/style.css`. Per exemple, quan el fitxer existeixi:

```css
@font-face {
    font-family: 'Press Start 2P';
    src: url('../assets/fonts/press-start-2p.woff2') format('woff2');
    font-display: swap;
}
```

No activis una regla amb una ruta inexistent. Documenta les versions i les llicències exactes que descarreguis.
