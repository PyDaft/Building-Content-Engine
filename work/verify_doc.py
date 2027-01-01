#!/usr/bin/env python3
"""Verify a Google Docs tab against the pydaft-brand document spec. Usage: verify_doc.py <read_doc.json> <tabId>"""
import json,sys
d=json.load(open(sys.argv[1]))['content']; tab=[t for t in d['tabs'] if t['tabProperties']['tabId']==sys.argv[2]][0]['documentTab']
INK=(41,43,58); MUTED=(91,96,115); OCEAN=(59,30,255)
rgb=lambda ts:(lambda c:tuple(round(c.get(k,0)*255) for k in('red','green','blue')))(ts.get('foregroundColor',{}).get('color',{}).get('rgbColor',{})) if ts.get('foregroundColor') else None
bad=[];n=0;fams=set();sizes={};cols={}
def flat(cs):
    for e in cs:
        if 'table' in e:
            for r in e['table']['tableRows']:
                for c in r['tableCells']: yield from ({**x,'_tbl':True} for x in flat(c['content']))
        else: yield e
for el in flat(tab['body']['content']):
    p=el.get('paragraph')
    if not p: continue
    ps=p['paragraphStyle']; nt=ps.get('namedStyleType')
    for r in p['elements']:
        tr=r.get('textRun')
        if not tr or not tr['content'].strip(): continue
        ts=tr['textStyle']; n+=1; txt=tr['content'][:30].strip()
        fam=(ts.get('weightedFontFamily') or {}).get('fontFamily'); fams.add(fam)
        sz=(ts.get('fontSize') or {}).get('magnitude') or 11; c=rgb(ts)  # unset = inherits the 11 pt Normal text default
        sizes[sz]=sizes.get(sz,0)+1; cols[c]=cols.get(c,0)+1
        if fam!='Outfit': bad.append(('font',fam,txt))
        if c not in (INK,MUTED,OCEAN): bad.append(('colour',c,txt))
        if 'link' in ts and c!=OCEAN: bad.append(('link colour',c,txt))
        if 'link' not in ts and c==OCEAN: bad.append(('ocean blue on non-link',txt))
        if sz not in (11,28,20,15,9,10): bad.append(('size',sz,txt))
        if ts.get('bold'): bad.append(('bold flag (use weight 600)',txt))
    if nt in('NORMAL_TEXT','HEADING_1','HEADING_2') and not el.get('_tbl'):
        want=150 if nt=='NORMAL_TEXT' else 120
        if abs((ps.get('lineSpacing') or 0)-want)>0.1: bad.append(('line spacing',nt,ps.get('lineSpacing')))
        if (ps.get('spaceAbove') or {}).get('magnitude',0)!=0: bad.append(('space above',nt))
        if nt=='NORMAL_TEXT' and (ps.get('spaceBelow') or {}).get('magnitude')!=3: bad.append(('space below',ps.get('spaceBelow')))
        if ps.get('alignment') not in(None,'START'): bad.append(('alignment',ps.get('alignment')))
st=tab['documentStyle']; print('page',st.get('pageSize'),'margins',st.get('marginTop'))
print('runs checked',n,'fonts',fams,'sizes',sizes,'colours',cols)
print('PASS' if not bad else 'FAIL'); [print(' ',b) for b in bad[:25]]
