import json,os,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL","")
F="abcdefgh"
D=(1,1,-1,-1);G=(-1,1,-1,1)
S=[];J=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1)
 for d in range(4):
  a,b=r+D[d],f+G[d]
  S.append(a*4+(b>>1) if 0<=a<8 and 0<=b<8 else -1)
  c,e=a+D[d],b+G[d]
  J.append((c*4+(e>>1),a*4+(b>>1)) if 0<=c<8 and 0<=e<8 else None)
def n(s):return F[((s&3)<<1)|((s>>2)&1)]+str((s>>2)+1)
def p(t):
 l,v,_=t.split();B=[0,0,0,0]
 for i,ch in enumerate(l):
  k="bBwW".find(ch)
  if k>=0:B[k]|=1<<i
 return B[0],B[1],B[2],B[3],0 if v=='b' else 1
V=[];W=[];X=[];Y=[]
for s in range(32):
 r,f=s>>2,((s&3)<<1)|((s>>2)&1)
 c=4*(2<=f<=5)
 V.append(100+r*6+10*(r==0)+c)
 W.append(175+6*(2<=f<=5)+4*(r==0))
 X.append(100+(7-r)*6+10*(r==7)+c)
 Y.append(175+6*(2<=f<=5)+4*(r==7))
def h(x,t):
 e=0
 while x:
  l=x&-x;e+=t[l.bit_length()-1];x^=l
 return e
def z(a,b,c,d):
 e=h(a,V)+h(b,W)-h(c,X)-h(d,Y)
 return e*6//5 if (a|b|c|d).bit_count()<=10 else e
def j(q,B,s,pa,ca,o):
 m=B[s*2];k=B[s*2+1];e=B[(1-s)*2]|B[(1-s)*2+1]
 g=(k>>q)&1
 ds=range(4) if g else (2*s,2*s+1)
 w=not g
 v=False
 for d in ds:
  t=J[q*4+d]
  if t is None:continue
  l,y=t
  if ((e>>y)&1) and not ((B[0]|B[1]|B[2]|B[3])>>l & 1):
   C=B[:]
   if w:C[s*2]&=~(1<<q)
   else:C[s*2+1]&=~(1<<q)
   if (B[(1-s)*2]>>y)&1:C[(1-s)*2]&=~(1<<y)
   else:C[(1-s)*2+1]&=~(1<<y)
   if w and (l>>2)==7-7*s:
    C[s*2+1]|=1<<l;o.append((pa+(l,),ca|(1<<y)));v=True;continue
   if w:C[s*2]|=1<<l
   else:C[s*2+1]|=1<<l
   j(l,C,s,pa+(l,),ca|(1<<y),o);v=True
 if not v and len(pa)>1:o.append((pa,ca))
def g(B,s):
 c=[];P=B[s*2]|B[s*2+1];Q=P
 while Q:
  l=Q&-Q;q=l.bit_length()-1;Q^=l;j(q,B,s,(q,),0,c)
 if c:return c
 o=[];O=B[0]|B[1]|B[2]|B[3];Q=P
 while Q:
  l=Q&-Q;q=l.bit_length()-1;Q^=l
  k=(B[s*2+1]>>q)&1
  ds=range(4) if k else (2*s,2*s+1)
  for d in ds:
   t=S[q*4+d]
   if t>=0 and not ((O>>t)&1):o.append(((q,t),0))
 return o
def a(B,s,m):
 pa,ca=m;f,t=pa[0],pa[-1];C=B[:]
 if (B[s*2]>>f)&1:
  C[s*2]&=~(1<<f)
  if (t>>2)==7-7*s:C[s*2+1]|=1<<t
  else:C[s*2]|=1<<t
 else:C[s*2+1]&=~(1<<f);C[s*2+1]|=1<<t
 C[(1-s)*2]&=~ca;C[(1-s)*2+1]&=~ca
 return C
N=0
BUD=15000
T={}
K={}
M=100000
def s(B,side,dep,al,be,pl):
 global N
 N+=1
 if N>BUD:raise StopIteration
 ao=al
 ke=(B[0],B[1],B[2],B[3],side)
 en=T.get(ke);tm=None
 if en is not None:
  sc,d,fl,tm=en
  if d>=dep:
   if fl==0:return sc
   if fl==1 and sc>=be:return sc
   if fl==2 and sc<=al:return sc
 mv=g(B,side)
 if not mv:return -M+pl
 if dep<=0 and mv[0][1]==0:
  e=z(B[0],B[1],B[2],B[3])
  return e if side==0 else -e
 def ok(m):
  if m==tm:return -1000000
  cp=m[1].bit_count()
  if cp:return -10000-cp*100
  if m==K.get(pl):return -5000
  return 0
 mv.sort(key=ok)
 be2=-M;bm=None;A=al
 for i,m in enumerate(mv):
  C=a(B,side,m)
  if i==0:sc=-s(C,1-side,dep-1,-be,-A,pl+1)
  else:
   sc=-s(C,1-side,dep-1,-A-1,-A,pl+1)
   if A<sc<be:sc=-s(C,1-side,dep-1,-be,-A,pl+1)
  if sc>be2:be2=sc;bm=m
  if be2>A:A=be2
  if A>=be:
   if m[1]==0:K[pl]=m
   break
 fl=1 if be2>=be else (2 if be2<=ao else 0)
 T[ke]=(be2,dep,fl,bm)
 return be2
def b(B,side,legal):
 global N,T,K
 ours=g(B,side)
 bt={''.join(n(x) for x in m[0]):m for m in ours}
 root=[bt[t] for t in legal if t in bt] or [ours[0]]
 N=0;T={};K={}
 be=root[0]
 for dep in range(1,30):
  cb=None;cs=-M;al=-M
  try:
   od=sorted(root,key=lambda m:0 if m==be else 1)
   for m in od:
    sc=-s(a(B,side,m),1-side,dep-1,-M,-al,1)
    if sc>cs:cs=sc;cb=m
    if sc>al:al=sc
  except StopIteration:break
  if cb is None:break
  be=cb
  if N>=BUD:break
 return ''.join(n(x) for x in be[0])
def q(path,body):
 if not E:raise SystemExit("no env")
 r=u.Request(E+path,json.dumps(body).encode(),{"content-type":"application/json"})
 with u.urlopen(r) as res:return json.load(res)
def main():
 while True:
  G=q("/game",{})
  if G["status"]=="done":break
  while G["status"]=="your_move":
   bm,bk,wm,wk,side=p(G["position"])
   mv=b([bm,bk,wm,wk],side,G["legal_moves"])
   G=q("/move",{"game":G["game"],"move":mv})
if __name__=="__main__":main()
