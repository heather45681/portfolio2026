"""Put tools/track/pf-track.html just before </body> (replaces an older copy). work01 gets it from gen.py."""
import re, sys, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
snip = (root / 'tools/track/pf-track.html').read_text(encoding='utf-8').strip()
def inject(s):
    s = re.sub(r'\n?<script id="pf-track">.*?</script>', '', s, flags=re.S)
    assert s.count('</body>') == 1
    return s.replace('</body>', snip + '\n</body>')
if __name__ == '__main__':
    for f in ['index.html', 'work02.html', 'work03.html', 'side-project.html', 'prototype.html']:
        p = root / f; p.write_text(inject(p.read_text(encoding='utf-8')), encoding='utf-8'); print('ok', f)
