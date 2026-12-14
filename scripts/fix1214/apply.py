#!/usr/bin/env python3
"""fix-wchc-1214: three text fixes before the Wayne County meeting (Shafaat, 14 Dec 2026).
1. Laser Treat: the 13% retention rise followed patient satisfaction tracking (CSAT/NPS), not digitizing
   (career evidence pack). Initiative page, 2 visible places + FAQ JSON-LD; corrections entry -7 added.
2. Initiative FAQ "What would an evaluator need": duplicated sentence removed.
3. Demo page + worklist app: stop inviting clinics to open their own export in the public demo;
   the upload stays for format tests with the sample file. English + Bangla.
Idempotent. Run from anywhere."""
import pathlib, sys, re
root = pathlib.Path(__file__).resolve().parent.parent.parent
def rep(f, old, new, n=1):
    p = root / f; s = p.read_text(encoding='utf-8')
    if old not in s and new in s: print(f'= {f} (already): {new[:50]}'); return
    if s.count(old) != n: sys.exit(f'{f}: expected {n}, found {s.count(old)}: {old[:70]}')
    p.write_text(s.replace(old, new), encoding='utf-8'); print(f'+ {f} x{n}: {new[:50]}')

# 1. Laser Treat attribution
rep('initiative.html',
    'Digitizing its operations cut about $0.5M a year in operating cost and lifted patient retention 13%.',
    'Digitizing its operations cut about $0.5M a year in operating cost, and introducing patient satisfaction tracking lifted patient retention 13%.')
rep('initiative.html',
    'digitizing its operations cut about $0.5M a year in operating cost and lifted patient retention 13%.',
    'digitizing its operations cut about $0.5M a year in operating cost, and introducing patient satisfaction tracking lifted patient retention 13%.', n=2)

# 2. duplicated sentence (the straight-apostrophe copy)
rep('initiative.html',
    "If the site's committee approves, a comparison group chosen at random inside the clinic gives a stronger reading; the worklist demo shows how that would be reported. If the site&rsquo;s committee approves,",
    "If the site&rsquo;s committee approves,")

# 3a. demo page
rep('dashboard-demo.html',
    '<td>Invented, or your own export (stays in your browser)</td>',
    '<td>Invented, or the sample file to test the format</td>')
rep('dashboard-demo.html',
    'Take a tour, or open your own export in the demo. It stays in your browser.',
    'Take a tour. Your IT team can test the file format with the sample file. Please do not load real patient files into this public demo; in a pilot, the list runs on your clinic&rsquo;s own systems.')

# 3b. worklist app (code string + Bangla map entry)
OLD_EN = 'Take a tour, or open your own export: it stays in this browser. Nothing is sent.'
NEW_EN = 'Take a tour. Your IT team can test the file format with the sample file. Please do not load real patient files here. Nothing is sent.'
rep('worklist/index.html', "'" + OLD_EN + "'", "'" + NEW_EN + "'")
rep('worklist/index.html',
    '"' + OLD_EN + '": "ঘুরে দেখুন, অথবা নিজের এক্সপোর্ট খুলুন: এটি এই ব্রাউজারেই থাকে। কিছুই পাঠানো হয় না।"',
    '"' + NEW_EN + '": "ঘুরে দেখুন। আপনার আইটি টিম নমুনা ফাইল দিয়ে ফাইলের ফরম্যাট পরীক্ষা করতে পারে। অনুগ্রহ করে এখানে আসল রোগীর ফাইল খুলবেন না। কিছুই পাঠানো হয় না।"')

# 1b. corrections entry -7 (visible + JSON-LD item 18)
ENTRY = ('<div class="rd" id="prevention-adoption-initiative-7"><div class="rk"><span class="rl">Clarified</span>'
 '<time datetime="2026-12-14">14 Dec 2026</time></div><div><b><a href="/initiative.html#why-me">Prevention Adoption Initiative</a>'
 ' &middot; Laser Treat results attributed to their causes</b><p>The page said digitizing Laser Treat Group&rsquo;s operations cut about '
 '$0.5M a year in operating cost and lifted patient retention 13%. The two results had different causes. The cost saving came from '
 'digitizing operations; the 13% rise in patient retention followed the introduction of patient satisfaction tracking (CSAT and NPS). '
 'Both places on the page now say so. The archived 17 November PDF still carries the earlier wording.</p></div></div>\n')
p = root / 'corrections.html'; s = p.read_text(encoding='utf-8')
if 'id="prevention-adoption-initiative-7"' in s: print('= corrections.html entry (already)')
else:
    anchor = '\n</div>\n<h2>Found something that does not hold</h2>'
    if s.count(anchor) != 1: sys.exit('corrections anchor not unique')
    s = s.replace(anchor, '\n' + ENTRY.rstrip('\n') + anchor)
    k = s.find('"position":17,'); e = s.find('}', k)
    item = (',{"@type":"ListItem","position":18,"name":"Prevention Adoption Initiative, Laser Treat results attributed to their causes",'
            '"url":"https://hsraep.org/corrections.html#prevention-adoption-initiative-7","description":"The cost saving came from digitizing '
            'operations; the 13% rise in patient retention followed patient satisfaction tracking (CSAT and NPS). The page now says so."}')
    s = s[:e+1] + item + s[e+1:]
    p.write_text(s, encoding='utf-8'); print('+ corrections.html entry -7 + JSON-LD item 18')
print('done: fix-wchc-1214')
