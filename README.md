# Albert Shamaev · Portfolio

Static one-page site (no build step). Hosted on GitHub Pages.

- `index.html` · page structure and copy
- `style.css` · design (palette at the top)
- `script.js` · video lengths, photo series and interactions
- `assets/video` · web MP4s · `assets/img` · posters and stills · `assets/photo` · photo series (+ `thumb/`)

## Editing CSS (since 30 Nov 2026)
The CSS is inlined into `index.html` for speed (Lighthouse 100). Edit `style.css` or `assets/fonts/fonts.css`, then run `python3 build.py` before committing. Fonts and the Lenis script are self-hosted in `assets/fonts` and `assets/js`. Images in the page use small `-400/-480/-640` variants via `srcset`. When you add a new poster, make a variant the same way.
