import json,os,sys
from urllib.request import Request as Q,urlopen as O
U=os.environ["MAKEFUN_ENV_URL"]
def J(p,b):
 return json.load(O(Q(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
S=["abcdefgh"[2*(i&3)+(i>>2&1)]+str(i//4+1)for i in range(32)]
D=[]
for i in range(32):
 r,k=i>>2,i&3;f=2*k+(r&1);w=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,f1=r+dr,f+df
  w.append(r1*4+(f1-(r1&1))//2 if 0<=r1<8 and 0<=f1<8 else -1)
 D.append(tuple(w))
D=tuple(D)
V=((0,1),(2,3))
A=((6,10),(0,4),(2,6),(6,10),(10,14),(16,20),(26,30),(0,0))
C=((0,2),(2,6),(2,6),(4,8),(4,8),(2,6),(2,6),(0,2))
def M(m,v,t,r):
 s=0
 while m:
  l=m&-m;i=l.bit_length()-1
  if r:i=31-i
  s+=v+t[i>>2][(0,1,1,0)[i&3]];m-=l
 return s
def E(B,W,K):
 return M(B&~K,100,A,0)+M(B&K,290,C,0)-M(W&~K,100,A,1)-M(W&K,290,C,1)
def f(B,W,K,u,o,kg,t,cp,ph,out):
 fo=W if t==0 else B
 oc=B|W
 gr=False
 for d in(0,1,2,3)if kg else V[t]:
  md=D[u][d];ln=D[md][d]if md>=0 else -1
  if ln<0:continue
  if(fo>>md)&1 and not(oc>>ln)&1:
   gr=True
   if t==0:B2,W2=B^(1<<u)|(1<<ln),W&~(1<<md)
   else:W2,B2=W^(1<<u)|(1<<ln),B&~(1<<md)
   K2=K&~(1<<md)
   if kg:K2=K2&~(1<<u)|(1<<ln)
   nc=cp|(1<<md);np=ph+(ln,)
   if not kg and(ln>>2)==(7 if t==0 else 0):out.append((o,ln,nc,np,True))
   else:f(B2,W2,K2,ln,o,kg,t,nc,np,out)
 if not gr and cp:out.append((o,u,cp,ph,False))
def g(B,W,K,t):
 own=B if t==0 else W
 cp=[];o=own
 while o:
  l=o&-o;i=l.bit_length()-1;o-=l
  f(B,W,K,i,i,(K>>i)&1,t,0,(i,),cp)
 if cp:return cp,True
 oc=B|W;out=[];o=own
 while o:
  l=o&-o;i=l.bit_length()-1;o-=l
  kg=(K>>i)&1
  for d in(0,1,2,3)if kg else V[t]:
   q=D[i][d]
   if q>=0 and not(oc>>q)&1:
    out.append((i,q,0,(i,q),not kg and(q>>2)==(7 if t==0 else 0)))
 return out,False
def y(B,W,K,t,nc,mv):
 fr,to,cp,_,pr=mv
 if t==0:B=B&~(1<<fr)|(1<<to);W&=~cp
 else:W=W&~(1<<fr)|(1<<to);B&=~cp
 K&=~cp
 if(K>>fr)&1:K=K&~(1<<fr)|(1<<to)
 if pr:K|=1<<to
 return B,W,K,1-t,0 if cp else nc+1
L=20000;n=0;T={}
class X(Exception):pass
def k(m,fo):
 cp=m[2]
 return -((cp&fo).bit_count()*2+cp.bit_count()),m[3]
def s(B,W,K,t,nc,dp,al,be,pl):
 global n
 n+=1
 if n>L:raise X
 if nc>=40:return 0
 ms,ic=g(B,W,K,t)
 if not ms:return -100000+pl
 if dp<=0:
  if not ic or pl>=28:
   return E(B,W,K)if t==0 else -E(B,W,K)
  dp=0
 key=(B,W,K,t)
 en=T.get(key);tm=None
 if en:
  ed,vl,fl,em=en
  tm=em
  if ed>=dp and pl>0:
   if fl==0:return vl
   if fl==1:al=max(al,vl)
   else:be=min(be,vl)
   if al>=be:return vl
 fo=(W if t==0 else B)&K
 if ic:ms.sort(key=lambda m:k(m,fo))
 if tm:
  for j,m in enumerate(ms):
   if m[3]==tm:ms.insert(0,ms.pop(j));break
 bs=-1e9;bm=ms[0];a2=al
 for mv in ms:
  v=-s(*y(B,W,K,t,nc,mv),dp-1 if dp>0 else 0,-be,-a2,pl+1)
  if v>bs:bs,bm=v,mv
  if v>a2:a2=v
  if a2>=be:break
 if pl>0:
  T[key]=(dp,bs,2 if bs<=al else(1 if bs>=be else 0),bm[3])
 return bs
def h(B,W,K,t,nc):
 global n
 ms,_=g(B,W,K,t)
 if len(ms)==1:return ms[0]
 n=0;bs=ms[0];dp=1
 while True:
  try:
   cu=None;a2=-1e9
   fo=(W if t==0 else B)&K
   ms,ic=g(B,W,K,t)
   if ic:ms.sort(key=lambda m:k(m,fo))
   for mv in ms:
    v=-s(*y(B,W,K,t,nc,mv),dp-1,-1e9,-a2,1)
    if cu is None or v>cu:cu,bm=v,mv
    if v>a2:a2=v
   bs=bm
  except X:break
  dp+=1
  if n>=L:break
 return bs
def p(pos):
 z,tn,nc=pos.split();B=W=K=0
 for i,ch in enumerate(z):
  if ch==".":continue
  if ch in"bB":B|=1<<i
  else:W|=1<<i
  if ch.isupper():K|=1<<i
 return B,W,K,0 if tn=="b" else 1,int(nc)
def w(mv):return "".join(S[i]for i in mv[3])
def z(lg,pos):
 return min(lg,key=lambda m:(0 if abs((S.index(m[2:4])>>2)-(S.index(m[:2])>>2))==2 else 1,-len(m),m))
def x(pos,lg):
 B,W,K,t,nc=p(pos)
 ms,_=g(B,W,K,t)
 if{w(m)for m in ms}!=set(lg):
  print("MM",pos,file=sys.stderr)
  return z(lg,pos)
 return w(h(B,W,K,t,nc))
while __name__=="__main__":
 gg=J("/game",{})
 if gg["status"]=="done":
  print("done",gg.get("wins"),gg.get("draws"),gg.get("losses"),file=sys.stderr);break
 while gg["status"]=="your_move":
  gg=J("/move",{"game":gg["game"],"move":x(gg["position"],gg["legal_moves"])})
 print(gg["game"],gg["outcome"],gg["reason"],file=sys.stderr)
