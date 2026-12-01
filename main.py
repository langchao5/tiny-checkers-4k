import random,os
def RC(s):
 r,k=divmod(s,4);return r,2*k+(1 if r%2==0 else 0)
def SQ(r,c):
 return r*4+c//2 if 0<=r<8 and 0<=c<8 and(r+c)%2 else-1
def MID(x,y):
 r1,c1=RC(x);r2,c2=RC(y);return SQ((r1+r2)//2,(c1+c2)//2)
DD=((-1,-1),(-1,1),(1,-1),(1,1))
ST=[[SQ(RC(s)[0]+x,RC(s)[1]+y)for x,y in DD]for s in range(32)]
LD=[[SQ(RC(s)[0]+2*x,RC(s)[1]+2*y)for x,y in DD]for s in range(32)]
FW={1:(0,1),-1:(2,3)};KR={1:0,-1:7}
def J(b,s,p,path,out):
 sd=1 if p>0 else-1;ext=0
 for d in(range(4)if abs(p)==2 else FW[sd]):
  m=ST[s][d];l=LD[s][d]
  if m<0 or l<0 or b[l]:continue
  v=b[m]
  if not v or(v>0)==(p>0):continue
  b[s]=0;b[m]=0;cr=abs(p)==1 and l//4==KR[sd];b[l]=2*sd if cr else p
  path.append(l);ext=1
  if cr:out.append(tuple(path))
  else:J(b,l,p,path,out)
  path.pop();b[s]=p;b[m]=v;b[l]=0
 if not ext and len(path)>1:out.append(tuple(path))
def G(b,sd,caponly=0):
 out=[]
 for s,p in enumerate(b):
  if p and(p>0)==(sd>0):J(b,s,p,[s],out)
 if out or caponly:return out
 for s,p in enumerate(b):
  if not p or(p>0)!=(sd>0):continue
  for d in(range(4)if abs(p)==2 else FW[sd]):
   t=ST[s][d]
   if t>=0 and not b[t]:out.append((s,t))
 return out
def D(b,mv):
 p=b[mv[0]];sd=1 if p>0 else-1;cap=[];b[mv[0]]=0;cur=mv[0]
 for nx in mv[1:]:
  if abs(nx//4-cur//4)==2:
   mid=MID(cur,nx);cap.append((mid,b[mid]));b[mid]=0
  cur=nx
 b[mv[-1]]=2*sd if abs(p)==1 and mv[-1]//4==KR[sd] else p
 return p,cap
def U(b,mv,u):
 p,cap=u;b[mv[0]]=p;b[mv[-1]]=0
 for m,v in cap:b[m]=v
PV=[ord(c)-48 for c in"0000JNNJBFFB<@@<7;;7366302205335"]
KV=[ord(c)-48 for c in"02202662288228822882266202200220"]
def ev(b):
 sc=0
 for s,p in enumerate(b):
  if p:sc+=(100+PV[s if p>0 else 31-s]if abs(p)==1 else 300+KV[s])*((p>0)*2-1)
 return sc
_r=random.Random(1234567)
Z=[_r.getrandbits(64)for _ in range(161)]
M=100000
class Abort(Exception):pass
class Pick:
 def __init__(self,budget=None):
  self.B=budget or 27500;self.tt={};self.kl={};self.hi={}
 def ng(self,b,sd,ck,d,a,be):
  self.n+=1
  if self.n>self.hard:raise Abort
  if ck>=40:return 0
  tm=None
  if d:
   k=Z[160]if sd<0 else 0
   for s,p in enumerate(b):
    if p:k^=Z[s*5+p+2]
   e=self.tt.get(k)
   if e:
    ed,evv,ef,em=e
    if ed>=d:
     if ef==0:return evv
     if ef==1:a=max(a,evv)
     if ef==2:be=min(be,evv)
     if a>=be:return evv
    tm=em
  ms=G(b,sd,1)if d==0 else G(b,sd)
  if not ms:return sd*ev(b)if d==0 else-M
  ms.sort(key=lambda mv:(0,0)if mv==tm else(1,-abs(b[MID(mv[0],mv[1])]))if abs(mv[1]//4-mv[0]//4)==2 else(2,0)if mv==self.kl.get(d)else(3,-self.hi.get(mv,0)))
  best=-M;bm=ms[0];a0=a
  for mv in ms:
   u=D(b,mv)
   try:v=-self.ng(b,-sd,0 if u[1] else ck+1,d-1 if d else 0,-be,-a)
   finally:U(b,mv,u)
   if v>best:best=v;bm=mv
   if v>a:a=v
   if a>=be:
    if not u[1]:
     self.kl[d]=mv;self.hi[mv]=self.hi.get(mv,0)+d*d
    break
  if d:self.tt[k]=(d,best,0 if a0<best<be else(2 if best<=a0 else 1),bm)
  return best
 def choose_move(self,b,sd,c=0,plies=0):
  b=list(b);ms=G(b,sd)
  if not ms:return None
  if len(ms)==1:return ms[0]
  self.hard=self.B;self.n=0;best=ms[0];d=1
  while 1:
   a=-M;cb=best
   try:
    for mv in ms:
     u=D(b,mv)
     try:v=-self.ng(b,-sd,0 if u[1] else c+1,d-1,-M,-a)
     finally:U(b,mv,u)
     if v>a:a=v;cb=mv
   except Abort:break
   best=cb;d+=1
  return best
NM=["abcdefgh"[RC(s)[1]]+str(8-s//4)for s in range(32)]
def play():
 import json,time,urllib.request as R
 E=os.environ["MAKEFUN_ENV_URL"];eng=Pick();MP={"b":1,"B":2,"w":-1,"W":-2}
 def post(p,d):
  for _ in range(9):
   try:return json.load(R.urlopen(R.Request(E+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"}),timeout=15))
   except Exception:time.sleep(1)
 while 1:
  g=post("/game",{})
  if g["status"]=="done":return
  while g["status"]=="your_move":
   f=g["position"].split();b=[0]*32
   for i,ch in enumerate(f[0]):b[(7-i//4)*4+i%4]=MP.get(ch,0)
   mv=eng.choose_move(b,1 if f[1]=="b" else-1,int(f[2]),g["plies"])
   g=post("/move",{"game":g["game"],"move":"".join(NM[s]for s in mv)})
if __name__=="__main__" and os.getenv("MAKEFUN_ENV_URL"):play()
