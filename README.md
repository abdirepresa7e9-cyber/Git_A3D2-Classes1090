# Cròniques del 1090 — Índex d’activitats

Índex acadèmic Dark Fantasy RPG amb HTML5 i CSS3, sense JavaScript ni dependències. Obre `index.html` al navegador. Els portals porten directament a una activitat independent.

## Estructura

```text
index.html
css/style.css
assets/                 # Il·lustracions SVG originals i favicon
practiques/
├── 01-html/AbdiRepresaPortili.html
├── 02-css/
│   ├── index.html
│   ├── AbdiRepresaPortili.css
│   └── demostracio.css
└── 03-portafoli/AbdiRepresaPortili.html
    ├── AbdiRepresaPortili.css
    └── media/            # Copia aquí els 13 recursos originals
originals/              # Còpies exactes dels dos fitxers facilitats (.txt)
README.md
VALIDACIO.md
```

- Figma (activitat 01): enllaç directe al wireframe extern. No necessita carpeta local.
- HTML (activitat 02): contingut del portafoli original, sense CSS.
- CSS (activitat 03): demostració visual sense imatges ni vídeos, amb el full d’estils original i una secció desplegable per consultar el codi o descarregar-lo.
- Portafoli (activitat 04): estructura i CSS originals, amb els enllaços als recursos multimèdia originals.

Els noms de les carpetes existents es mantenen per no trencar els enllaços ni haver de moure els recursos multimèdia. La numeració visual correspon a l’ordre de les quatre activitats.

## Afegir una activitat

1. Crea `practiques/05-nova-activitat/`.
2. Desa-hi el fitxer `index.html`, el CSS i els recursos de la nova pràctica. Si el fitxer té un altre nom, utilitza aquest nom en l’enllaç.
3. Obre l’`index.html` principal. Dins de `<div class="portal-grid">`, copia un `<article class="portal">` complet.
4. Canvia l’identificador, el número, el títol, la descripció i l’adreça `href`. Pots reutilitzar una il·lustració existent o afegir-ne una de nova.

Exemple complet d’una targeta:

```html
<article class="portal" id="activitat-05">
    <div class="portal-art">
        <img src="assets/images/portals/fortalesa.svg" width="240" height="136" alt="" loading="lazy">
        <span class="portal-glow ambient" aria-hidden="true"></span>
        <span class="region-number">ACTIVITAT 05</span>
    </div>
    <div class="portal-content">
        <p class="eyebrow">Nova regió</p>
        <h3>Nova activitat</h3>
        <p class="subtitle">Tema de la pràctica</p>
        <p>Descripció de l’activitat.</p>
        <a class="button primary" href="practiques/05-nova-activitat/index.html">
            Entrar al portal <span aria-hidden="true">›</span>
        </a>
    </div>
</article>
```

Per tornar a l’índex des d’una activitat que es troba a `practiques/nom/`, afegeix al seu HTML:

```html
<a href="../../index.html#activitats">Tornar a l’índex</a>
```

No cal editar el CSS general per afegir targetes: el Grid les distribueix automàticament en 3, 2 o 1 columna segons l’amplada. No utilitzis rutes absolutes amb `/` inicial si el projecte es publica en un repositori de GitHub Pages.

## Recuperar els recursos del portafoli

Copia tots els fitxers de la carpeta `media/` del teu portafoli original a `practiques/03-portafoli/media/`. Els noms ja estan enllaçats exactament com a la captura. L’activitat HTML utilitza la mateixa carpeta amb rutes relatives `../03-portafoli/media/`, de manera que no cal duplicar res. El portafoli utilitza `media/`. El PDF del currículum també té un enllaç de descàrrega. No cal modificar el codi. Els arxius multimèdia no formen part del ZIP perquè només se n’ha facilitat una captura.

- `cv-abdi-represa-ferrer.pdf`
- `abdi.webp`
- `energia.mp4`
- `curriculum.webp`
- `foc.mp4`
- `personatge.glb`
- `explosio.webp`
- `escut.mp4`
- `explosio.mp4`
- `escut.webp`
- `personatge.webp`
- `foc.webp`
- `energia.webp`

## Personalització i publicació

Els colors i les tipografies de l’índex es defineixen a `:root` de `css/style.css`. Les il·lustracions SVG són originals del projecte. No s’han inclòs fonts externes: s’utilitzen les alternatives del sistema. Els continguts originals de l’autor s’identifiquen amb CC BY-NC-SA 4.0 al peu de l’índex.

A GitHub, puja el contingut de la carpeta del projecte a l’arrel del repositori. Ves a Settings → Pages → Deploy from a branch → main → / (root) → Save. Si ja tens un repositori amb pràctiques, conserva els fitxers existents i adapta els enllaços a les rutes reals.
