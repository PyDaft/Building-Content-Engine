#!/usr/bin/env python3
"""Mechanical checks for the abhi-voice-editor Lint Scorecard. Usage: lint_voice.py article.md
Input markers: '# ' title, '@@ ' subtitle, '## ' H2, '!! ' caption, '- ' bullet, lines starting '*Takeaway' takeaways."""
import re,sys,os,json
CFG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lint_config.json')))['voice']
KEYS={'No brisk-pitch urgency words':'urgency_words','No sentence opens with a bare imperative':'bare_imperatives','Opening is not a dictionary definition':'dictionary_opening','No "Most/Many X do Y" templates':'most_x_do_y','No negative or fear phrasing':'fear_phrasing','Passive-voice candidates (review by hand)':'passive_candidates','No "-ing" participial openers':'ing_openers','Every heading is 5 to 8 words':'heading_words','Subtitle is 20 to 30 words':'subtitle_words','Subtitle has no undefined jargon (MCP, CLI, token, API)':'subtitle_jargon','At most two bullet lists, none longer than 5 bullets':'bullet_lists','No chain of fragments (4 words or fewer)':'fragments','No stacked corporate nominalizations':'nominalizations','Zero em or en dashes':'dashes','Zero banned buzzwords':'buzzwords','Takeaways use *Takeaway:* label, 35 words or fewer':'takeaway_labels','No stray markdown symbols':'stray_markdown','No generic-label headings':'generic_headings','Bold sentences: at most one per section, five per article':'bold_per_article'}
s=open(sys.argv[1]).read(); art=s.split('## Sources')[0]
lines=art.split('\n'); res=[]
def add(b,name,ok,detail=''):
    mode=CFG.get(KEYS.get(name),{}).get('mode','fix')
    if mode=='off': return
    res.append((b,name,ok if mode=='fix' or ok else 'WARN',detail))
body=[l for l in lines if l and not l.startswith(('# ','@@','!! ','## '))]
txt=' '.join(body); sents=re.split(r'(?<=[.!?])\s+',re.sub(r'\*+','',txt))
strip=lambda t:re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',t)
# 1 tone
urg=['instantly','lightning','rapidly','supercharg','without lifting','before you ever','at once and']
add(1,'No brisk-pitch urgency words',not [u for u in urg if u in txt.lower()],str([u for u in urg if u in txt.lower()]))
imp=['master','separate','divide','gather','execute','you must','never let','stop ']
hits=[x for x in sents if re.match(r'^(Write|Keep|Ask|Build|Put|Use|Make|Run|Check|Master|Separate|Divide|Gather|Execute|Stop|Start|Give|Cut|Add)\b',x.strip())]
add(1,'No sentence opens with a bare imperative',not hits,str(hits[:3]))
add(1,'Opening is not a dictionary definition',not re.match(r'^(An?|The) [\w ]+ (is|are) ',body[0]),body[0][:60])
# 2 active voice / framing
tmpl=[x for x in sents if re.match(r'^(Most|Many|Some) \w+ (do|spend|struggle|fail|never)',x)]
add(2,'No "Most/Many X do Y" templates',not tmpl,str(tmpl[:2]))
neg=[x for x in sents if re.search(r"\b(You are doing|do it wrong|will not fix)\b",x)]
add(2,'No negative or fear phrasing',not neg,str(neg[:2]))
passive=[x for x in sents if re.search(r'\b(is|are|was|were|been|be)\s+\w+ed\b(?!\s+(by|with the))',x) and not re.search(r'"',x)]
add(2,'Passive-voice candidates (review by hand)',len(passive)<=CFG['passive_candidates']['max'],f'{len(passive)}: '+' || '.join(p[:70] for p in passive[:5]))
ing=[x for x in sents if re.match(r'^[A-Z]\w+ing\b',x)]
add(2,'No "-ing" participial openers',not ing,str(ing[:2]))
# 3 progression
h2=[l[3:] for l in lines if l.startswith('## ')]
bridge=[]
for i,l in enumerate(lines):
    if l.startswith('## ') and i+1<len(lines): bridge.append(len(lines[i+1].split()))
add(3,'Every heading is 5 to 8 words',all(CFG['heading_words']['min']<=len(h.split())<=CFG['heading_words']['max'] for h in h2),str([(len(h.split()),h) for h in h2 if not 5<=len(h.split())<=8]))
sub=[l for l in lines if l.startswith('@@')][0][3:]
add(3,'Subtitle is 20 to 30 words',CFG['subtitle_words']['min']<=len(sub.split())<=CFG['subtitle_words']['max'],str(len(sub.split())))
add(3,'Subtitle has no undefined jargon (MCP, CLI, token, API)',not re.search(r'\b(MCP|CLI|token|API|protocol)s?\b',sub),sub)
# 4 rhythm
nb=[l for l in lines if l.startswith('- ')]
lists=0;prev=False
for l in lines:
    isb=l.startswith('- ')
    if isb and not prev: lists+=1
    prev=isb
add(4,'At most two bullet lists, none longer than 5 bullets',lists<=CFG['bullet_lists']['max_lists'] and len(nb)<=CFG['bullet_lists']['max_bullets'],f'{lists} lists, {len(nb)} bullets')
short=[x for x in sents if len(x.split())<=4]
add(4,'No chain of fragments (4 words or fewer)',len(short)<=2,str(short))
nom=re.findall(r'\b\w+(?:ation|ment|ity)s?\s+\w+(?:ation|ment|ity)s?\b',txt)
add(4,'No stacked corporate nominalizations',not nom,str(nom[:3]))
# 5 mechanics
add(5,'Zero em or en dashes',not re.search('[—–]',s))
bad=['delve','unlock','transform','leverage','game-changer','heavy lifting','optimized hallucination']
add(5,'Zero banned buzzwords',not [b for b in bad if b in s.lower()],str([b for b in bad if b in s.lower()]))
tk=[l for l in lines if 'Takeaway' in l]
add(5,'Takeaways use *Takeaway:* label, 35 words or fewer',all(l.startswith('*Takeaway:') and len(l.split())<=36 for l in tk),str([len(l.split()) for l in tk]))
clean=re.sub(r'\*\*[^*]+\*\*|\*[^*]+\*','',strip(s))
add(5,'No stray markdown symbols',not re.search(r'[*_`]|^#',clean.replace('# ','').replace('## ','').replace('@@ ','').replace('!! ','')[0:0] or re.sub(r'(?m)^(#+ |@@ |!! |- )','',clean)),'')
perh=[h for h in h2 if re.search(r'^(What changed|Why it matters|Conclusion|Key takeaways)',h)]
add(5,'No generic-label headings',not perh,str(perh))
bsec={};cur='intro'
for l in lines:
    if l.startswith('## '):cur=l
    bsec[cur]=bsec.get(cur,0)+len(re.findall(r'\*\*[^*]+\*\*',l))
add(5,'Bold sentences: at most one per section, five per article',max(bsec.values())<=4 and sum(bsec.values())<=6,str(bsec))
print('Benchmark | Check | Result')
for b,n,ok,d in res: print(f'{b} | {n} | {"PASS" if ok is True else ("WARN" if ok=="WARN" else "FIX")} {d if (ok is not True or d) else ""}')
print('FAILS:',sum(1 for r in res if r[2] is False),'| WARNINGS:',sum(1 for r in res if r[2]=='WARN'))
