import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
PM=[8,12,12,8,6,10,10,6,12,16,16,12,18,22,22,18,24,28,28,24,34,38,38,34,48,52,52,48,42,46,46,42]
PK=[0,4,6,2,4,8,6,2,4,8,10,6,8,12,10,6,6,10,12,8,6,10,8,4,2,6,8,4,2,6,4,0]
L=25000;D=10;T={};Y_={};N=[0]
class C(Exception):pass
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q,timeout=9)as r:return json.load(r)
 except Exception:return{"status":"error"}
def F(i):return 2*(i&3)+(i>>2&1),i>>2
def I(f,r):
 return(r<<2)+((f-(r&1))>>1)if 0<=f<8 and 0<=r<8 and(f+r)%2==0 else-1
B=[];J={}
for _i in range(32):
 _f,_r=F(_i);_w=[]
 for _a,_b in((1,1),(-1,1),(1,-1),(-1,-1)):
  _m=I(_f+_a,_r+_b);_l=I(_f+2*_a,_r+2*_b);_w.append((_m,_l,_b))
  if _m>=0 and _l>=0:J[(_i,_l)]=_m
 B.append(_w)
def K(b,i,p,s,a):
 o=[]
 for m,l,dr in B[i]:
  if p==s and dr*s<0:continue
  if m>=0 and l>=0 and b[m]*s<0 and b[l]==0:
   v=b[m];b[m]=0;b[i]=0;b[l]=p
   if p==s and((s==1 and(l>>2)==7)or(s==-1 and(l>>2)==0)):o.append(a+[l])
   else:
    x=K(b,l,p,s,a+[l]);o.extend(x if x else[a+[l]])
   b[m]=v;b[i]=p;b[l]=0
 return o
def g(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=K(b,i,p,s,[i])
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for a,l,dr in B[i]:
    if p==s and dr*s<0:continue
    if a>=0 and b[a]==0:m.append([i,a])
 return m
def A(b,m,s):
 p=b[m[0]];b[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs((z>>2)-(a>>2))==2:b[J[(a,z)]]=0
 e=m[-1]
 if p==s and((s==1 and(e>>2)==7)or(s==-1 and(e>>2)==0)):p*=2
 b[e]=p
def E(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p==1:t+=100+PM[i]+(8 if i<4 else 0);n+=1
  elif p==2:t+=175+PK[i];n+=1
  elif p==-1:t-=100+PM[31-i]+(8 if i>=28 else 0);n+=1
  elif p==-2:t-=175+PK[31-i];n+=1
 return t+t*(24-n)//40
def S(b,s,dep,al,be,q,y):
 N[0]+=1
 if N[0]>L:raise C
 if q>=40:return 0
 tb=(tuple(b),s);k=tb+(dep,q)
 e=T.get(k)
 if e is not None:
  v,f=e
  if f==0 or(f==1 and v>=be)or(f==2 and v<=al):return v
 ms=g(b,s)
 t=Y_.get(tb)
 if t:
  for j,m in enumerate(ms):
   if m[0]*32+m[1]==t:ms.insert(0,ms.pop(j));break
 if not ms:return-10000+y
 cp=abs((ms[0][1]>>2)-(ms[0][0]>>2))==2
 if dep<=0 and not cp:
  v=s*E(b);T[k]=(v,0);return v
 if cp:ms.sort(key=len,reverse=True)
 bs=-10**9;a=al;ct=0;bm=ms[0]
 for m in ms:
  n=b[:];A(n,m,s)
  v=-S(n,-s,dep-1,-be,-a,0 if cp else q+1,y+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:ct=1;break
 Y_[tb]=bm[0]*32+bm[1]
 T[k]=(bs,2 if bs<=al else 1 if ct else 0)
 return bs
def H(b,s,q):
 ms=g(b,s)
 if len(ms)==1:return ms,ms[0],None
 ms.sort(key=lambda m:(-len(m),-sum((100 if abs(b[J[(a,z)]])==1 else 175)for a,z in zip(m,m[1:])if abs((z>>2)-(a>>2))==2),-(PM[m[-1]]if b[m[0]]==s else PK[m[-1]])))
 N[0]=0;bt=ms[0];bv=None
 for dep in range(1,D+1):
  try:
   cu=None;cv=-10**9;a=-10**9
   for m in ms:
    n=b[:];A(n,m,s)
    v=-S(n,-s,dep-1,-10**9,-a,0 if abs((m[1]>>2)-(m[0]>>2))==2 else q+1,1)
    if v>cv:cv=v;cu=m
    if v>a:a=v
   bt,bv=cu,cv;ms.remove(cu);ms.insert(0,cu)
  except C:break
 return ms,bt,bv
def Y(pos):
 t=pos.split();mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 return[mp[c]for c in t[0]],(1 if t[1]=='b' else-1),int(t[2])
def M(i):
 f,r=F(i);return chr(97+f)+str(r+1)
while 1:
 G_=P("/game",{})
 if G_.get("status")in("done","error"):break
 T.clear();Y_.clear()
 while G_.get("status")=="your_move":
  b,s,q=Y(G_["position"])
  ms,bt,bv=H(b,s,q)
  if bv is not None and bv<=-2000:
   z=P("/resign",{"game":G_["game"]})
   if z.get("status")=="error":break
   G_=z;continue
  ok=0
  for m in[bt]+[x for x in ms if x!=bt]:
   z=P("/move",{"game":G_["game"],"move":"".join(M(i)for i in m)})
   if z.get("status")!="error":G_=z;ok=1;break
  if not ok:
   z=P("/resign",{"game":G_["game"]})
   if z.get("status")=="error":break
   G_=z
