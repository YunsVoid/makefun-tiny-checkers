import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
S=[];J=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);s=[];j=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   d=r1*4+((f1-(r1&1))>>1);s.append((d,dr))
   r2,f2=r+2*dr,f+2*df
   if 0<=r2<8 and 0<=f2<8:j.append((d,r2*4+((f2-(r2&1))>>1),dr))
 S.append(s);J.append(j)
PM=[6]*4+[2,4,4,2,2,6,6,2,4,8,8,4,8,12,12,8,12,16,16,12,20,24,24,20]+[0]*4
R=[[2]*4,[2,4,4,2],[4,6,6,4],[6,10,10,6]];PK=[v for r in R+R[::-1] for v in r]
BUD=25000
TT={};K={};N=0
class T(Exception):pass
def ev(b):
 t=0;u=0
 for i,p in enumerate(b):
  if p==1:t+=100+PM[i]
  elif p==2:t+=275+PK[i]
  elif p==-1:t-=100+PM[31-i]
  elif p==-2:t-=275+PK[31-i]
  if p:
   q=p//abs(p)
   for d,dr in S[i]:
    if b[d]==0 and (abs(p)>1 or dr==q):u+=q;break
 return t+5*u
def jumps(b,i,s,path,k):
 out=[];p=b[i]
 for m,d,dr in J[i]:
  if b[d]==0 and b[m]*s<0 and (abs(p)==2 or dr==s):
   mp=b[m];b[i]=0;b[m]=0;b[d]=p
   c=abs(p)==1 and (d>>2)==7*(s>0)
   if c:b[d]=2*s
   if c:out.append((path+(d,),k+((m,mp),)))
   else:
    q=jumps(b,d,s,path+(d,),k+((m,mp),))
    out+=q if q else [(path+(d,),k+((m,mp),))]
   b[i]=p;b[m]=mp;b[d]=0
 return out
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=jumps(b,i,s,(i,),())
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d,dr in S[i]:
    if b[d]==0 and (abs(p)==2 or dr==s):m.append(((i,d),()))
 return m
def do(b,mv,s):
 path,k=mv;p=b[path[0]];ch=[(path[0],p)];b[path[0]]=0
 for m,mp in k:ch.append((m,mp));b[m]=0
 e=path[-1];ch.append((e,0))
 b[e]=2*s if abs(p)==1 and (e>>2)==7*(s>0) else p
 return ch
def un(b,ch):
 for i,v in reversed(ch):b[i]=v
def order(b,s,mv,d):
 def sc(m):
  path,k=m;v=0
  for _,mp in k:v+=275-175*(abs(mp)==1)
  if abs(b[path[0]])==1 and (path[-1]>>2)==7*(s>0):v+=60
  if (path[0],path[-1]) in K.get(d,()):v+=400
  return -v
 return sorted(mv,key=sc)
def qs(b,s,a,be,qd):
 global N
 N+=1
 if N>BUD:raise T
 st=s*ev(b)
 if st>=be:return be
 if st>a:a=st
 if qd<=0:return a
 c=[m for m in gen(b,s) if m[1]]
 if not c:return a
 for mv in order(b,s,c,0):
  ch=do(b,mv,s);v=-qs(b,-s,-be,-a,qd-1);un(b,ch)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,s,d,a,be,ply,nc):
 global N
 N+=1
 if N>BUD:raise T
 if nc>=40:return 0
 key=(tuple(b),s);e=TT.get(key)
 if e and e[0]>=d:
  _,v,fl,_=e
  if fl==0 or fl==1 and v>=be or fl==2 and v<=a:return v
 if d<=0:return qs(b,s,a,be,8)
 mv=gen(b,s)
 if not mv:return -100000+ply
 mv=order(b,s,mv,ply)
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 a0=a;best=-10**9;bm=mv[0]
 for m in mv:
  ch=do(b,m,s);v=-sr(b,-s,d-1,-be,-a,ply+1,0 if m[1] else nc+1);un(b,ch)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   k=K.setdefault(ply,[]);z=(m[0][0],m[0][-1])
   if z not in k:k.insert(0,z);del k[2:]
   TT[key]=(d,best,1,bm);return best
 TT[key]=(d,best,0 if best>a0 else 2,bm)
 return best
def parse(mv,b):
 p=[]
 for k in range(0,len(mv),2):
  f=F.index(mv[k]);r=int(mv[k+1])-1;p.append(r*4+((f-(r&1))>>1))
 t=[]
 for a,z in zip(p,p[1:]):
  if abs((a>>2)-(z>>2))==2:
   m=next(x for x,d,_ in J[a] if d==z);t.append((m,b[m]))
 return (tuple(p),tuple(t))
def choose(b,s,legal,nc):
 mine=[parse(m,b) for m in legal]
 if len(mine)==1:return mine[0]
 global N
 N=0;best=mine[0]
 for d in range(1,14):
  try:
   a=-10**9;cur=best
   for m in order(b,s,mine,0):
    ch=do(b,m,s);v=-sr(b,-s,d-1,-10**9,-a,1,0 if m[1] else nc+1);un(b,ch)
    if v>a:a=v;cur=m
   best=cur
  except T:break
 return best
def post(path,body):
 req=urllib.request.Request(U+path,data=json.dumps(body).encode())
 try:
  with urllib.request.urlopen(req) as r:return json.load(r)
 except Exception:raise
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();b=[[1,2,-1,-2,0]["bBwW.".index(c)] for c in ps[0]];s=1 if ps[1]=="b" else -1
  mv=choose(b,s,g["legal_moves"],int(ps[2]))
  g=post("/move",{"game":g["game"],"move":"".join(F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1) for i in mv[0])})
