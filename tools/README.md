# tools

Scripts for building and checking the site. Not deployed: the Cloudflare build only copies `*.html`, `dc.js` and `img/`.

## case01/gen.py — case study 01 mockups

The phone mockups and diagrams in `work01.html` are written in HTML/CSS by this script, not drawn by hand.

```
python3 tools/case01/gen.py .
```

- It reads the original page from commit `9132219` (`git show 9132219:work01.html`), injects the mockup CSS, blocks and scripts, and writes `work01.html`. Running it again gives the same file.
- **To change a mockup, edit `gen.py` and run it again. Do not edit `work01.html` by hand**: the next run overwrites it. (If you must edit `work01.html` directly, stop using this script.)
- What it adds: the Before/After hero, the Email-removal flow (decision 1), before/after phones for decisions 2, 3 and 6, the "visual judgment in the design system" section, tap-to-zoom on phones (Clarity event `mockup_zoom`), the results figures (`.mk-from`), the language toggle style, and the og:image.
- Mockup notes must come from the existing case text. Don't invent reasons for Fifi's decisions.

The case 01 cover images (`img/case01-cover-zh.png`, `-en.png`) were made from screenshots of the hero at 3× and placed on a 3200×2400 orange canvas.

## Checks

Set up once per machine:

```
pip install playwright pillow && playwright install chromium
mkdir -p /tmp/fs && cd /tmp/fs && npm i @fontsource/noto-sans-tc @fontsource/bricolage-grotesque
```

Then, from the repo root:

```
ln -sfn /tmp/fs/node_modules/@fontsource __fs     # local fonts (Google Fonts can't be reached from the cloud shell)
python3 -m http.server 8787 &
SHOTS=/tmp/shots python3 tools/case01/site.py      # all portfolio pages, zh/en, 5 widths
kill %1; rm __fs
```

| Script | What it checks |
|---|---|
| `site.py` | index, work01–03, side-project, prototype: console errors, broken images, leftover `{{…}}`, horizontal overflow, text under 11px; full-page shots at 1440 and 390 |
| `audit.py` | work01 and prototype at 5 widths, mockup count, language switch |
| `clip2.py` | text that spills out of its box (one flow caption is absolutely positioned on purpose) |
| `shot.py <lang> <width> <prefix>` | screenshots of each mockup block |
| `verify4.py` | results figures, language toggles, case 01 covers, tap-to-zoom |
| `proto2.py`, `proto3.py` | prototype scenarios (login, lock, sign-up, OTP, saved credentials) in zh and en |

The server and the check must run in the same shell command: background processes are stopped between commands.

## track/ — portfolio tracking (Clarity)

`track/pf-track.html` is one script on index, work01–03, side-project and prototype. `python3 tools/track/inject.py .` puts it before `</body>` of every page except work01, which gets it from `gen.py`. Change the script there, then run both.

- `?ref=<name>` on any portfolio URL (one name per application, e.g. `?ref=wonder`) sets the Clarity tag `pf_ref`; it stays for the rest of that visit.
- Events: `pf_case_open` (tag `pf_case` 01/02/03, from the home page), `pf_hifi_jump`, `pf_hifi_view`, `pf_prototype_open`, `pf_resume_click`, `pf_contact_click` (tag `pf_contact` email/linkedin). Case 01 also has `mockup_zoom`.
