import json,os,urllib.request as U
M=(1<<64)-1
A=M//255;H=A<<7
R8=255<<56;R1=255
U9=~(H|R8)&M;U7=~(A|R8)&M;D9=~A&M;D7=~H&M
CN=0x3C3C3C3C0000
W=[0,0,2,4,7,11,16,0]
AD=[(255<<8*r,W[r],W[7-r])for r in range(1,7)]
Q=[i>>2<<3|((i&3)<<1|i>>2&1)for i in range(32)]
L=[[[r*8+f if 0<=r<8>f>=0 else -1 for r,f in[((s>>3)+2*a,(s&7)+2*b)]][0]for a,b in((1,1),(1,-1),(-1,-1),(-1,1))]for s in range(64)]
MT=99999;N=0;LM=19000;TT={}
def C(u,t,o,k,bl):
 if bl:d=((((u&U9)<<9)&t&U9)<<9)|((((u&U7)<<7)&t&U7)<<7)|((((k&D9)>>9)&t&D9)>>9)|((((k&D7)>>7)&t&D7)>>7)
 else:d=((((u&D9)>>9)&t&D9)>>9)|((((u&D7)>>7)&t&D7)>>7)|((((k&U9)<<9)&t&U9)<<9)|((((k&U7)<<7)&t&U7)<<7)
 return d&~o>0
def J(f,q,k,a,b,o,t,c,out,w):
 j=0
 for d in range(a,b+1):
  z=L[q][d]
  if z<0 or o>>z&1:continue
  m=q+z>>1
  if not t>>m&1:continue
  j=1;s=c|1<<m
  if k<1 and w>>z&1:out.append(f|z<<6|4096|s<<13)
  else:J(f,z,k,a,b,o^1<<m,t^1<<m,s,out,w)
 if j<1 and c:out.append(f|q<<6|c<<13)
def G(bm,bk,wm,wk,sd,h):
 o=bm|bk|wm|wk;bl=sd<1;out=[]
 if bl:u=bm|bk;t=wm|wk;k=bk;w=R8
 else:u=wm|wk;t=bm|bk;k=wk;w=R1
 if h<0:h=C(u,t,o,k,bl)
 if h:
  d0=0 if bl else 2;b=u
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l
   if k>>q&1:J(q,q,1,0,3,o,t,0,out,w)
   else:J(q,q,0,d0,d0+1,o,t,0,out,w)
  return out
 if bl:g=((u&U9,9),(u&U7,7),(k&D9,-9),(k&D7,-7))
 else:g=((u&D9,-9),(u&D7,-7),(k&U9,9),(k&U7,7))
 e=~o
 for s,dl in g:
  d=(s<<dl if dl>0 else s>>-dl)&e
  while d:
   l=d&-d;t=l.bit_length()-1;d^=l
   f=t-dl;out.append(f|t<<6|(4096 if k>>f&1<1 and(t>55 if bl else t<8)else 0))
 return out
def V(bm,bk,wm,wk,sd):
 s=100*(bm.bit_count()-wm.bit_count())+145*(bk.bit_count()-wk.bit_count())
 for m,a,b in AD:s+=(bm&m).bit_count()*a-(wm&m).bit_count()*b
 s+=4*((bm&R1).bit_count()-(wm&R8).bit_count())+3*((bk&CN).bit_count()-(wk&CN).bit_count())
 return s if sd<1 else-s
def Y(bm,bk,wm,wk,m,bl):
 c=m>>13;f=m&63;t=m>>6&63
 if bl:
  if bm>>f&1:
   bm^=1<<f
   if m&4096:bk|=1<<t
   else:bm|=1<<t
  else:bk^=1<<f|1<<t
  return bm,bk,wm&~c,wk&~c
 if wm>>f&1:
  wm^=1<<f
  if m&4096:wk|=1<<t
  else:wm|=1<<t
 else:wk^=1<<f|1<<t
 return bm&~c,bk&~c,wm,wk
def S(d,al,be,p,bm,bk,wm,wk,sd,q):
 global N
 N+=1
 if N>LM:raise KeyError
 if q>39:return 0
 bl=sd<1
 if d<1:
  if not C(bm|bk if bl else wm|wk,wm|wk if bl else bm|bk,bm|bk|wm|wk,bk if bl else wk,bl):return V(bm,bk,wm,wk,sd)
  h=1
 else:h=-1
 if d<0:d=0
 ky=(bm,bk,wm,wk,sd)
 e=TT.get(ky);tm=-1
 if e:
  td,sc,mm=e;tm=mm
  if td>=d and(sc>=be or sc<=al):return sc
 mv=G(bm,bk,wm,wk,sd,h)
 if not mv:return p-MT
 if len(mv)<2:d+=1
 mv.sort(key=lambda m:(m!=tm,-(m>>13).bit_count()))
 bt=-MT-1;bv=mv[0]
 for m in mv:
  c=m>>13
  y=Y(bm,bk,wm,wk,m,bl)
  sc=0-S(d-1,-be,-al,p+1,y[0],y[1],y[2],y[3],1-sd,0 if c else q+1)
  if sc>bt:bt=sc;bv=m
  if sc>al:al=sc
  if al>=be:break
 TT[ky]=(d,bt,bv)
 return bt
def K(bm,bk,wm,wk,sd,q,bu):
 global N,LM
 N=0
 mv=G(bm,bk,wm,wk,sd,-1)
 if len(mv)<2:return mv[0]
 bt=mv[0];od=list(range(len(mv)))
 for d in range(1,40):
  LM=10**9 if d<2 else bu
  try:
   cu=-MT-1;b0=bt;sc=[]
   for i,ii in enumerate(od):
    m=mv[ii];y=Y(bm,bk,wm,wk,m,sd<1);c=0 if m>>13 else q+1
    v=0-S(d-1,-cu-1 if i else -MT-1,-cu if i else MT+1,1,y[0],y[1],y[2],y[3],1-sd,c)
    if v>cu and i:v=0-S(d-1,-MT-1,-cu,1,y[0],y[1],y[2],y[3],1-sd,c)
    sc.append((v,ii))
    if v>cu:cu=v;b0=m
   od=[i for _,i in sorted(sc,key=lambda x:-x[0])]
   bt=b0
   if cu>MT-999:break
  except KeyError:break
 return bt
def nm(s):return"abcdefgh"[s&7]+str((s>>3)+1)
def ps(x):
 t=x.split();r=[0,0,0,0]
 for i,c in enumerate(t[0]):
  j=".bBwW".find(c)
  if j:r[j-1]|=1<<Q[i]
 return(*r,t[1]>"b",int(t[2]if len(t)>2 else 0))
u=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
def R(p,b):
 return json.loads(U.urlopen(U.Request(u+p,json.dumps(b).encode(),{"content-type":"application/json"})).read())
g=R("/game",{})
while g["status"]!="done":
 while g["status"]=="your_move":
  bm,bk,wm,wk,sd,q=ps(g["position"])
  m=K(bm,bk,wm,wk,sd,q,LM)
  a=nm(m&63);b=nm(m>>6&63);l=g["legal_moves"]
  g=R("/move",{"game":g["game"],"move":([x for x in l if x[:2]==a and x[-2:]==b]+l)[0]})
 g=R("/game",{})
