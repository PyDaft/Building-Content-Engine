import sys
from sketch import *
from templates import _t,_lines
W,H=1920,1080
def head(eyebrow,title):
    return (_t(96,120,eyebrow,15,600,MUTED).replace("<text ",'<text letter-spacing="0.08em" ')+_t(96,190,title,52,700))
def box(x,y,w,h,lines,seed,ic,tint=None,size=27,weight=500):
    # x,y centre
    o=sketch_box(x-w/2,y-h/2,w,h,seed,tint=tint)+_lines(x,y+6,lines,size,weight)
    o+=icon(ic,x+w/2-50,y-h/2+14,34,seed+9)
    return o,(x-w/2,y-h/2,w,h)
def arrow(a,b,box_to,seed,label=None,thick=14,gap=16,sx=None):
    ex,ey=edge_point(a[0],a[1],box_to[0],box_to[1],box_to[2],box_to[3],gap)
    fr,bb=swoosh_arrow(a[0],a[1],ex,ey,thick,seed)
    return fr,bb
def finish(name,body,occ,seed,flavor_used,blot_box=None,n=3):
    back,front=dress(W,H,occ,seed,n,blot_box,False,top=230,k=1.2,blue_ok=flavor_used!="tilted_card")
    svg=page_svg(W,H,back+body+front)
    open(name+'.svg','w').write(svg)

# ---- P1 image 1
def p1i1():
    out="";occ=[(96,80,1100,140)]
    out+=head("GUARDRAIL METRIC","A guardrail names a number, a limit and an action")
    b1,r1=box(330,600,420,200,["Average order value"],3,"coins",tint=TINT)
    b2,r2=box(960,600,420,200,["Drop of no more","than 10%"],4,"target")
    for t,cx in(("NUMBER",330),("THRESHOLD",960),("ACTION",1590)):
        out+=_t(cx,430 if cx<1500 else 400,t,15,600,MUTED,"middle").replace("<text ",'<text letter-spacing="0.08em" ')
    focal,fl=focal_mark(1590,600,440,260,7,None)
    a1,ba=arrow((560,600),0,(960,600,420,200),21)
    a1,ba=swoosh_arrow(560,600,740,600,14,21)
    a2,bb=swoosh_arrow(1190,600,1350,600,14,22)
    out+=a1+a2+b1+b2+focal+_lines(1590,600,["Alert and hold","the ship decision"],29,700)
    occ+=[r1,r2,(1370,460,440,280),ba,bb,(300,400,1500,60)]
    finish('i1',out,occ,5,fl)
# ---- P1 image 2
def p1i2():
    out=head("THE SHIP RULE","Ship only when the main number rises and guardrails hold")
    occ=[(96,80,1500,140)]
    b1,r1=box(330,600,420,200,["Main number:","conversion rose?"],31,"chart")
    b2,r2=box(930,600,460,240,["Guardrails inside limits?","Order value, abandonment,","support tickets"],32,"list",tint=TINT,size=25)
    a1,ba=swoosh_arrow(560,600,680,600,14,41)
    focal,fl=focal_mark(1560,430,360,200,8,None)
    b3,r3=box(1560,780,360,160,["Alert and review","before shipping"],33,"search")
    a2,bb=swoosh_arrow(1170,560,1360,450,14,42)
    a3,bc=swoosh_arrow(1170,650,1360,760,14,43,color=MIST)
    out+=a1+a2+a3+b1+b2+b3+focal+_lines(1560,430,["Ship"],42,700)
    out+=_t(1170,440,"all inside",20,500,MUTED)+_t(1170,790,"one crossed",20,500,MUTED)
    occ+=[r1,r2,r3,(1360,320,400,220),ba,bb,bc]
    finish('i2',out,occ,6,fl)
# ---- P2 image 1
def p2i1():
    out=head("EVAL SET AS A GUARDRAIL","One eval set turns answer quality into a number you can compare")
    occ=[(96,80,1700,140)]
    b1,r1=box(300,450,380,150,["Current version"],51,"doc")
    b2,r2=box(300,760,380,150,["New version"],52,"doc")
    b3,r3=box(870,600,420,260,["One eval set:","a fixed list of","questions"],53,"list",tint=TINT)
    a1,ba=swoosh_arrow(500,470,650,560,14,61)
    a2,bb=swoosh_arrow(500,740,650,650,14,62)
    focal,fl=focal_mark(1570,600,460,280,9,None)
    a3,bc=swoosh_arrow(1100,600,1310,600,14,63)
    out+=a1+a2+a3+b1+b2+b3+focal+_lines(1570,600,["Compare pass rates:","hold the launch if","the new one is lower"],27,700)
    occ+=[r1,r2,r3,ba,bb,bc,(1330,440,480,320)]
    finish('i3',out,occ,7,fl)
def p2i2():
    out=head("BUILDING THE EVAL SET","Synthetic cases widen the set, and real traffic sets the limits")
    occ=[(96,80,1750,140)]
    b1,r1=box(330,460,440,160,["Synthetic test","cases"],71,"chat")
    b2,r2=box(1000,460,440,160,["Eval set:","what you check"],72,"list",tint=TINT)
    b3,r3=box(330,790,440,160,["Real traffic"],73,"person")
    focal,fl=focal_mark(1300,790,560,240,10,None)
    a1,ba=swoosh_arrow(570,460,740,460,14,81)
    a2,bb=swoosh_arrow(570,790,990,790,14,82)
    out+=a1+a2+b1+b2+b3+focal+_lines(1300,790,["Thresholds:","how often failures happen"],29,700)
    out+=_t(655,430,"widen",20,500,MUTED,"middle")+_t(780,715,"counted from",20,500,MUTED,"middle")
    occ+=[r1,r2,r3,ba,bb,(1010,660,600,260)]
    finish('i4',out,occ,8,fl)
globals()[sys.argv[1]]()
