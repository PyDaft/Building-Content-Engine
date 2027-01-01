import re,json,sys
TAB=sys.argv[2]; src=sys.argv[1]
INK={'red':41/255,'green':43/255,'blue':58/255}; MUTED={'red':91/255,'green':96/255,'blue':115/255}; OCEAN={'red':59/255,'green':30/255,'blue':1.0}
col=lambda c:{'color':{'rgbColor':c}}
raw=open(src).read().rstrip('\n').split('\n'); lines=[]; rows=[]
for l in raw:
    if l.startswith('| '):
        rows.append([c.strip() for c in l[2:].split('|')])
        if not (lines and lines[-1]=='[[TABLE]]'): lines.append('[[TABLE]]')
    else: lines.append(l)
json.dump(rows,open('tbl_rows.json','w'))
paras=[]
for l in lines:
    kind='p'
    if l=='[[TABLE]]': paras.append(['tbl','',[]]); continue
    if l.startswith('# '): kind='h1'; l=l[2:]
    elif l.startswith('@@ '): kind='sub'; l=l[3:]
    elif l.startswith('## '): kind='h2'; l=l[3:]
    elif l.startswith('!! '): kind='cap'; l=l[3:]
    elif l.startswith('- '): kind='bul'; l=l[2:]
    elif l.startswith('*Takeaway'): kind='take'; l=l.strip('*')
    spans=[];out='';pos=0
    for m in re.finditer(r'\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*|\*([^*]+)\*',l):
        out+=l[pos:m.start()]
        if m.group(1): spans.append((len(out),len(out)+len(m.group(1)),'link',m.group(2)));out+=m.group(1)
        elif m.group(3): spans.append((len(out),len(out)+len(m.group(3)),'bold',None));out+=m.group(3)
        else: spans.append((len(out),len(out)+len(m.group(4)),'ital',None));out+=m.group(4)
        pos=m.end()
    out+=l[pos:]
    if kind=='bul': spans.append((0,out.index(':')+1,'bold',None))
    if kind=='src':pass
    paras.append([kind,out,spans])
# sources section: after the '## Sources' heading mark paragraphs as 'src'
seen=False
for p in paras:
    if p[0]=='h2' and p[1]=='Sources': seen=True; continue
    if seen:
        p[0]='src'; m=re.search(r'https?://\S+$',p[1])
        if m: p[2]=[(m.start(),m.end(),'link',m.group(0))]
text='\n'.join(p[1] for p in paras)+'\n'
u=lambda t:len(t.encode('utf-16-le'))//2
R=lambda a,b:{'startIndex':a,'endIndex':b,'tabId':TAB}
end=1+u(text)
p1=[{'insertText':{'location':{'index':1,'tabId':TAB},'text':text}},
 {'updateParagraphStyle':{'range':R(1,end),'paragraphStyle':{'namedStyleType':'NORMAL_TEXT','lineSpacing':150,'spaceAbove':{'magnitude':0,'unit':'PT'},'spaceBelow':{'magnitude':3,'unit':'PT'},'alignment':'START'},'fields':'namedStyleType,lineSpacing,spaceAbove,spaceBelow,alignment'}}]
p2=[{'updateTextStyle':{'range':R(1,end-1),'textStyle':{'weightedFontFamily':{'fontFamily':'Outfit','weight':400},'fontSize':{'magnitude':11,'unit':'PT'},'foregroundColor':col(INK),'bold':False,'italic':False,'underline':False},'fields':'weightedFontFamily,fontSize,foregroundColor,bold,italic,underline'}}]
def tstyle(a,b,**k):
    fam=k.pop('weight',None); f=[]
    st={}
    if fam is not None: st['weightedFontFamily']={'fontFamily':'Outfit','weight':fam}; f.append('weightedFontFamily')
    for key,v in k.items():
        st[key]=v; f.append(key)
    p2.append({'updateTextStyle':{'range':R(a,b),'textStyle':st,'fields':','.join(f)}})
def pstyle(a,b,**k):
    p1b.append({'updateParagraphStyle':{'range':R(a,b),'paragraphStyle':k,'fields':','.join(k.keys())}})
p1b=[]
idx=1;bul=[]
for kind,t,spans in paras:
    a=idx;b=a+u(t);idx=b+1
    if kind=='h1':
        pstyle(a,b+1,namedStyleType='HEADING_1',lineSpacing=120); tstyle(a,b,weight=600,fontSize={'magnitude':28,'unit':'PT'})
    elif kind=='sub': tstyle(a,b,weight=300,fontSize={'magnitude':15,'unit':'PT'},foregroundColor=col(MUTED))
    elif kind=='h2':
        pstyle(a,b+1,namedStyleType='HEADING_2',lineSpacing=120); tstyle(a,b,weight=600,fontSize={'magnitude':20,'unit':'PT'})
    elif kind=='cap': tstyle(a,b,fontSize={'magnitude':9,'unit':'PT'},foregroundColor=col(MUTED))
    elif kind=='take': tstyle(a,b,italic=True)
    elif kind=='src': tstyle(a,b,fontSize={'magnitude':10,'unit':'PT'})
    elif kind=='bul': bul.append((a,b+1))
    elif kind=='tbl': print('TABLE_PLACEHOLDER_INDEX',a)
    for sa,sb,ty,ex in spans:
        if ty=='bold': tstyle(a+sa,a+sb,weight=600)
        elif ty=='ital': tstyle(a+sa,a+sb,italic=True)
        else: tstyle(a+sa,a+sb,link={'url':ex},underline=True,foregroundColor=col(OCEAN))
groups=[]
for a,b in bul:
    if groups and groups[-1][1]==a: groups[-1][1]=b
    else: groups.append([a,b])
# bullets shift indexes when created: apply from the last group to the first
for a,b in reversed(groups): p1b.append({'createParagraphBullets':{'range':R(a,b),'bulletPreset':'BULLET_DISC_CIRCLE_SQUARE'}})
json.dump(p1+p1b,open('v2_p1.json','w')); json.dump(p2,open('v2_p2.json','w'))
print(len(p1+p1b),len(p2),end)
