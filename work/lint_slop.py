#!/usr/bin/env python3
"""Phrase and pattern slop check.
Usage: lint_slop.py article.md   (exit 1 on any FIX hit)
Reads slop_patterns.json beside this file. Skips '## Sources' and everything after it,
and any line starting '[ABHI:'. Never edit slop_patterns.json to make a draft pass;
only Abhi changes it."""
import re,sys,os,json
D=os.path.dirname(os.path.abspath(__file__))
C=json.load(open(os.path.join(D,'slop_patterns.json')))
args=sys.argv[1:]
s=open(args[0]).read().split('## Sources')[0]
s=re.sub(r'^(# |@@ |!! )','',s,flags=re.M)
s=re.sub(r'^\s*\[ABHI:[^\n]*\]','',s,flags=re.M)
def ctx(m): a=max(0,m.start()-45);return s[a:m.end()+45].replace('\n',' ')
hits=[]
for g in C['phrase_groups']:
    if g['mode']=='off':continue
    for it in g['items']:
        for m in re.finditer(r'(?<![\w-])'+re.escape(it).replace(r'\ ',r'\s+')+r'(?![\w-])',s,re.I):
            hits.append((g['mode'],g['name'],it,ctx(m)))
for r in C['regex_rules']:
    if r['mode']=='off':continue
    fl=sum({'i':re.I,'m':re.M}[c] for c in r['flags'])
    for m in re.finditer(r['regex'],s,fl): hits.append((r['mode'],r['name'],m.group(0).strip()[:50],ctx(m)))
for mode in ('fix','warn'):
    for h in [x for x in hits if x[0]==mode]: print(f"{mode.upper():4} | {h[1]} | {h[2]!r} | ...{h[3]}...")
f=sum(1 for h in hits if h[0]=='fix');w=sum(1 for h in hits if h[0]=='warn')
print(f'SLOP FIXES: {f}, WARNINGS: {w}');sys.exit(1 if f else 0)
