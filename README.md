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

## Portals automàtics i progressió

La web continua sent HTML i CSS estàtics. Python només genera l’índex abans de publicar-lo; no cal instal·lar res al navegador. El registre `activitats.json` conserva la identitat de cada activitat. **No l’esborris ni el tornis a inicialitzar quan actualitzis la web.**

### Configuració inicial a GitHub (una sola vegada)

1. Integra els fitxers nous i modificats a l’arrel del repositori existent, sense substituir ni eliminar la carpeta `practiques/03-portafoli/media/` ni altres pràctiques pròpies. Inclou `.github/workflows/activitats.yml` (la carpeta `.github` pot estar oculta; al Finder prem Cmd + Maj + punt). Si ja tens un altre workflow que publica GitHub Pages, evita dos desplegaments simultanis: conserva aquest com a únic workflow de publicació.
2. A **Settings → General → Features**, activa **Issues**. A **Settings → Actions → General**, permet l’execució de GitHub Actions i els permisos necessaris d’escriptura del workflow (`contents: write` i `issues: write`). Les polítiques de l’organització i la protecció de branques han de permetre els commits del bot.
3. A **Settings → Pages → Build and deployment → Source**, selecciona **GitHub Actions**. Si ja estava activat, mantén-lo. El workflow publica la web explícitament perquè els commits del token automàtic no desencadenen la publicació tradicional des d’una branca.
4. Fes commit i push dels fitxers a la branca predeterminada. A **Actions**, executa manualment «Portals automàtics i GitHub Pages» si cal una primera execució, i comprova que els jobs `prepara` i `publica` finalitzin correctament. Els canvis a la branca predeterminada activaran el workflow.

### Afegir una activitat a GitHub

- Puja un fitxer directament dins de `practiques/` o crea-hi una carpeta nova (una carpeta per activitat, amb el seu HTML, CSS i recursos). No posis activitats noves dins d’una carpeta ja registrada.
- Fes commit a la branca predeterminada. El workflow detecta les rutes noves de primer nivell dins de `practiques/`, ignorant carpetes ocultes i README.
- A **Issues** apareixerà una sol·licitud «Nom del portal: practiques/…». Obre-la i escriu un comentari, per exemple `nom: Flexbox`. Només les persones amb permisos d’escriptura poden registrar activitats. El bot genera la targeta, modifica l’índex, desa el registre i publica la web. No cal editar cap HTML ni CSS manualment.
- Si tens més d’una activitat pendent, respon una per una quan el workflow anterior hagi acabat, per evitar que GitHub substitueixi execucions pendents en la cua de concurrència.
- Si puges una carpeta, es prioritza `index.html` o `index.htm`; si només conté un HTML, s’obre directament. Si només conté un fitxer, s’obre aquest. Quan no hi ha una entrada clara, el sistema crea una pàgina de llista de fitxers. Els fitxers no HTML s’obren o es descarreguen segons el navegador.

### Edicions, substitucions i nivell

Modificar o afegir fitxers dins d’una carpeta registrada no crea una activitat. Substituir un fitxer amb el mateix nom i ruta tampoc suma XP. Si canvies el nom o la ruta de l’arrel d’una activitat, elimina la ruta anterior i, a la nova sol·licitud, respon `substitueix: practiques/ruta-antiga` en lloc de `nom:`. Es conserva el registre i l’XP. Mantén les rutes originals si altres pàgines hi enllacen directament.

Cada activitat nova confirmada suma 100 XP. Cada 500 XP s’assoleix un nou nivell. El nivell comença a 1. Les quatre activitats inicials (tres locals i Figma) donen 400 XP. L’XP és simbòlica i acumulada; una eliminació no resta XP, i recuperar la mateixa ruta registrada no en suma. El comptador mostra les activitats disponibles, distingint les pujades al repositori i l’enllaç extern de Figma. No compta els fitxers CSS, imatges o vídeos interns com a activitats separades.

### Alternativa local (sense GitHub Actions)

Si treballes des de VS Code, copia primer la nova carpeta o fitxer dins de `practiques/`. Obre el terminal a l’arrel i executa:

```sh
python3 tools/activitats.py local
```

El terminal et demanarà el nom de cada activitat nova. Pots prémer Enter per ajornar-la, o escriure `substitueix: practiques/ruta-antiga`. Després fes commit de tots els canvis, incloent `index.html`, `activitats.json` i `portals/` si s’ha creat. No cal executar aquesta ordre si utilitzes les sol·licituds automàtiques de GitHub.

El codi de generació està a `tools/activitats.py` i el workflow a `.github/workflows/activitats.yml`. No editis els blocs delimitats pels comentaris `PROGRES AUTOMATIC` i `PORTALS AUTOMATICS` de l’índex. La resta del disseny es conserva.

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
