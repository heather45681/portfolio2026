# NOVA hi-fi sign-up page (case 01, "side study" section)

`kv.html` draws four screens (desktop and phone, light and dark) for a fictional brand, NOVA. Backgrounds (`bg_*.jpg`) and the gift box (`gift-d.png`, `gift-m.png`) are Fifi's assets; the type, form and layout are HTML/CSS.

To re-export the site images (`img/nova-*.webp`):

```
cd tools/nova
ln -sfn /tmp/fs/node_modules/@fontsource __fs   # needs @fontsource/poppins, inter, noto-sans-tc
python3 -m http.server 8790 &                    # then run export.py in the same command
python3 export.py                                # writes x-*.png next to the html; convert to WebP q86
```

Rules kept on purpose: no people, chips, coins or money; no "18+" clause or "Official Partner"; slogan "Every step, a new star."; Phone tab first, as in case 01.
