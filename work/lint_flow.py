#!/usr/bin/env python3
"""Flow and warmth lint for Abhi's articles. Complements lint_voice.py (which catches bad patterns).
This one checks for the presence of good patterns. Usage: lint_flow.py article.md|.txt"""
import re,sys,os,json,statistics as st
CFG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lint_config.json')))['flow']
raw=open(sys.argv[1]).read()
lines=[l.strip() for l in raw.splitlines() if l.strip()]
if not any(l.startswith(('# ','@@')) for l in lines): lines=lines  # plain text: first two lines are title and subtitle
body=[l for l in lines if not l.startswith(('#','!!','@@','Image ','Sources'))]
if not any(l.startswith('# ') for l in lines): body=body[2:]
# plain paragraphs only (skip title/subtitle/headings/captions)
paras=[re.sub(r'[*_`]|\[([^\]]+)\]\([^)]*\)',lambda m:m.group(1) or '',l) for l in body]
paras=[p for p in paras if len(p.split())>12]
text=' '.join(paras)
sents=[s.strip() for s in re.split(r'(?<=[.?!])\s+',text) if len(s.split())>1]
wl=[len(s.split()) for s in sents]
words=len(text.split())
res=[]
def chk(name,ok,detail,key=None):
    mode=CFG.get(key,{}).get('mode','fix') if key else 'fix'
    if mode=='off': return
    res.append((name,'PASS' if ok else ('FIX' if mode=='fix' else 'WARN'),detail))
# 1 meta-narration (article describing itself)
meta=re.findall(r"[^.]*\b(this piece|this article|this post|walks? through|I walk through|below, I|in this (piece|article))\b[^.]*\.",text,re.I)
chk('No sentence narrates the article itself (maximum 1, as a road-map in the opening)',len(meta)<=CFG['narration_max']['max'],f'{len(meta)} found','narration_max')
# 2 vague referents: "each one", "both", "it/this/that" opening a sentence in the first 3 paragraphs w/o antecedent is hard; flag "each one" and "what each"
vag=re.findall(r"[^.]*\b(what each one|where each one|each one)\b[^.]*\.",' '.join(lines[:3]),re.I)
chk('Opening lines (title, subtitle, first paragraph) have no dangling "each one" referents',not vag,f'{len(vag)} found','dangling_each_one')
# 3 second person or shared-situation doorway in first paragraph
first=paras[0] if paras else ''
door=bool(re.search(r"\b(Imagine|you|your|How do you)\b",first,re.I))
chk('First paragraph opens from the reader\'s situation (speaks to "you", or "Imagine...")',door,first[:90],'opens_from_reader')
# 4 scene opener in third person
scene=bool(re.match(r"^(A|An|The) [a-z ]{3,30}(asks|sits|walks|opens|stares|looks)\b",first))
chk('No staged third-person scene as the opening',not scene,first[:60],'staged_scene')
# 5 connective density per 100 words
conn=len(re.findall(r"\b(because|so that|which is why|which means|yet|that is why|whereas|while|since|so the|so you|but|although|though|instead|as a result|this is why|the reason)\b",text,re.I))
d=conn*100/max(words,1)
chk(f"Reasoning is joined, not listed (at least {CFG['connectives_per_100']['min']} connectives per 100 words)",d>=CFG['connectives_per_100']['min'],f'{d:.2f} per 100 words','connectives_per_100')
# 6 sentence length rhythm
avg=st.mean(wl);sd=st.pstdev(wl);short=sum(1 for w in wl if w<=7)/len(wl);long_=sum(1 for w in wl if w>=26)/len(wl)
chk('Sentence length: average within range',CFG['sentence_avg_words']['min']<=avg<=CFG['sentence_avg_words']['max'],f'avg {avg:.1f}','sentence_avg_words')
chk('Sentence length varies (spread above minimum)',sd>=CFG['sentence_spread_min']['min'],f'sd {sd:.1f}','sentence_spread_min')
chk('Few clipped sentences',short<CFG['clipped_share_max']['max'],f'{short:.0%}','clipped_share_max')
# 7 paragraph pickup: share of paragraphs whose first sentence uses a back-reference or connective
pick=sum(1 for p in paras[1:] if re.match(r"^(That|Those|These|This|Now|So|But|Yet|Because|Once|Here|With that|Beyond|Next|Still|Even|The next|The same|Put another way|In practice|Take )",p))
share=pick/max(len(paras)-1,1)
res.append(('Paragraph pickup (advisory): paragraphs opening with a back-reference','INFO',f'{share:.0%}'))
# 8 definition placement: first MCP/CLI/token mention defined within 25 words (only if present)
# 9 mechanical filler lists of three
tri=len(re.findall(r"\b[\w' -]{3,25}, [\w' -]{3,25},? and [\w' -]{3,25}\b",text))
res.append(('Three-item lists (advisory, tool lists are fine)','INFO',str(tri)))
# 10 reader address
you=len(re.findall(r"\byou(r)?\b",text,re.I))
chk('Speaks to the reader directly (you/your count)',you>=CFG['you_count_min']['min'],f'{you}','you_count_min')

# 11 demonstrative / pronoun openers that point back without naming the idea
dem=[x for x in sents if re.match(r"^(That|This|Those|These|Such|Both|Either|It|They|Here)\b",x)]
chk('Sentences name their subject: at most 1 per 150 words open with That/This/Those/These/Both/It/They',len(dem)<=max(CFG['pointer_openers']['floor'],words//CFG['pointer_openers']['per_words']),f'{len(dem)}: '+' | '.join(d[:40] for d in dem[:5]),'pointer_openers')
# 12 contrast scaffolds ("not X, but Y", "not in X")
sc=re.findall(r"[^.]*(\bnot (?:just |only |in |on )?[\w' -]{2,30}, (?:but|and not)\b|, not (?:in|on|as|by)\b|\bisn't [\w' -]{2,25}, it's\b)[^.]*\.",text)
chk('No "not X, but Y" contrast scaffolds',len(sc)==0,f'{len(sc)} found','not_x_but_y')
# 13 subtitle: names the problem or gain, no tool names and no heavy words
sub=''
for l in lines:
    if l.startswith('@@'): sub=l[3:]
if not sub and len(lines)>1 and not lines[1].startswith('#'): sub=lines[1] if not lines[0].startswith('#') else ''
heavy=re.findall(r"\b(tools?|toolkits?|plugins?|judgment|judgement|leverage|architectural|paradigm|robust|seamless|ecosystem|framework)\b",sub,re.I)
chk('Subtitle speaks to the reader\'s problem, with no tool names or heavy words',not heavy,f'{heavy}','subtitle_clean')

# 14 condescending, lecturing or demeaning tone (hard fail)
tone=[m.group(0) for m in re.finditer(r"\b(obviously|of course|clearly|simply put|everyone knows|as everyone knows|it goes without saying|needless to say|any (?:competent|good|serious) \w+|you (?:must|need to|have to|should never)|stop (?:doing|using|writing|treating)|you are (?:wrong|doing it wrong)|most people (?:get|do) (?:this|it) wrong|don't (?:be|make the mistake)|the mistake (?:most|many)|just (?:do|use|write|add|ask))\b",text,re.I)]
chk('No condescending, lecturing or demeaning tone',len(tone)<=CFG['condescending_tone']['max'],str(tone[:4]),'condescending_tone')
# 15 person drift: piece addresses the reader as "you", so the reader's role should not turn third person
drift=re.findall(r"\b(?:a|the|every|each) product managers?\b|\bproduct managers (?:can|should|need|must|will|often|already)\b|\b(?:a|the) (?:founder|leader|marketer|engineer|designer)\b(?= (?:can|should|needs|must|will))",text,re.I)
chk('Reader stays "you" (no drift into "a product manager" style third person)',len(drift)<=CFG['third_person_drift']['max'],f'{len(drift)}: {drift[:3]}','third_person_drift')
# 16 retired opener and rush-to-a-claim phrases (Abhi, 25 Nov 2026); always a FIX
full=raw.split('## Sources')[0]
ever=re.findall(r"\bif you(?:'ve| have|’ve) ever\b",full,re.I)
chk('No "If you have ever..." anywhere',not ever,f'{len(ever)} found')
rush=[m.group(0) for m in re.finditer(r"\b(changes everything|the real (?:problem|question|story|issue) is|here(?:'|’)s the (?:thing|catch)|the truth is|game[- ]chang\w+|never again|wake-up call|nobody (?:is )?talk\w+ about|will never be the same)\b",full,re.I)]
chk('No stock dramatic-claim phrases (the reviewer judges the rest)',not rush,str(rush[:4]))
print('Check | Result | Detail')
for r in res: print(' | '.join(r))
print('FIXES:',sum(1 for r in res if r[1]=='FIX'),'| WARNINGS:',sum(1 for r in res if r[1]=='WARN'))
