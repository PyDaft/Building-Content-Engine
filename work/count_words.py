#!/usr/bin/env python3
"""Word count gate. Usage: count_words.py article.md [more.md]. Exit 1 if any file is outside 850 to 1250.
Counts title, subtitle, headings, body, bullets and table cells. Leaves out captions (!!), [ABHI] slots,
link addresses and everything from '## Sources' onward."""
import re,sys
bad=False
for path in sys.argv[1:]:
    t=open(path,encoding='utf-8').read()
    t=re.split(r'(?m)^## Sources\s*$',t)[0]
    t=re.sub(r'(?m)^!! .*$','',t)
    t=re.sub(r'\[ABHI:[^\]]*\]','',t)
    t=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',t)
    t=re.sub(r'(?m)^(@@|#+|-) ','',t).replace('|',' ')
    n=sum(1 for w in t.split() if re.search(r'[A-Za-z0-9]',w))
    ok=850<=n<=1250; bad|=not ok
    print(f"{path}: {n} words, {'PASS' if ok else 'FIX (range 850 to 1250)'}")
sys.exit(1 if bad else 0)
