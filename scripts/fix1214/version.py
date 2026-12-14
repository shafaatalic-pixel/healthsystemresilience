#!/usr/bin/env python3
"""version-1214: initiative page re-versioned as 14 December 2026 (Shafaat, 14 Dec 2026), after the
fix-wchc-1214 corrections. New dated PDF assets/HSREP_Prevention_Adoption_Initiative_Page_2026-12-14.pdf.
The 17 Nov and 23 Oct PDFs stay as archived (Zenodo). The 14 Dec Zenodo DOI goes on the line after the deposit
(run with --doi 10.5281/zenodo.NNNN). Idempotent."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent.parent
def rep(f, old, new):
    p = root / f; s = p.read_text(encoding='utf-8')
    if old not in s and new in s: print(f'= {f} (already): {new[:60]}'); return
    if s.count(old) != 1: sys.exit(f'{f}: expected 1, found {s.count(old)}: {old[:80]}')
    p.write_text(s.replace(old, new), encoding='utf-8'); print(f'+ {f}: {new[:60]}')
D17 = '<a href="https://doi.org/10.5281/zenodo.24300064" target="_blank" rel="noopener">doi:10.5281/zenodo.24300064</a>'
if '--doi' in sys.argv:
    doi = sys.argv[sys.argv.index('--doi') + 1]
    rep('initiative.html', '(PDF)</a>. The 17 November 2026 version is archived on Zenodo as ' + D17 + ';',
        f'(PDF)</a>. This version is archived on Zenodo as <a href="https://doi.org/{doi}" target="_blank" rel="noopener">doi:{doi}</a>; the 17 November 2026 version as ' + D17 + ';')
    sys.exit(0)
rep('initiative.html', 'Printed from hsraep.org/initiative.html · version dated 17 November 2026 ·',
    'Printed from hsraep.org/initiative.html · version dated 14 December 2026 ·')
rep('initiative.html', '"inLanguage": "en", "dateModified": "2026-11-17"}', '"inLanguage": "en", "dateModified": "2026-12-14"}')
rep('initiative.html',
    'This version is dated <time datetime="2026-11-17">17 November 2026</time>; earlier versions are archived as dated copies. A dated PDF of this version, with every tab and question expanded: <a href="assets/HSREP_Prevention_Adoption_Initiative_Page_2026-11-17.pdf" download>initiative page, 17 November 2026 (PDF)</a>. This version is archived on Zenodo as ' + D17 + ';',
    'This version is dated <time datetime="2026-12-14">14 December 2026</time>; earlier versions are archived as dated copies. A dated PDF of this version, with every tab and question expanded: <a href="assets/HSREP_Prevention_Adoption_Initiative_Page_2026-12-14.pdf" download>initiative page, 14 December 2026 (PDF)</a>. The 17 November 2026 version is archived on Zenodo as ' + D17 + ';')
rep('corrections.html',
    'Both places on the page now say so. The archived 17 November PDF still carries the earlier wording.</p>',
    'Both places on the page now say so, and the page was re-issued as its 14 December 2026 version with a new dated PDF. The archived 17 November PDF still carries the earlier wording.</p>')
rep('initiative.html', '<style id="pai-clear30">.pai-what', '<style id="pai-clear30">@media print{html body nav.hs-mbar{display:none!important}}.pai-what')  # phone strip off the printed PDF
print('done: version-1214')
