import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
S=[];J=[]
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4)%2;s=[];j=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  s.append(x*4+y//2 if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1)
  x,y=r+2*a,f+2*b
  j.append(((r+a)*4+(f+b)//2,x*4+y//2) if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else(-1,-1))
 S.append(tuple(s));J.append(tuple(j))
W=[(0,1,2,3),(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
A=[0,0,2,4,7,11,16,0]
P=[];K=[]
for q in range(32):
 r,f=q//4,(q%4)*2+(q//4)%2;v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 P.append(v);K.append(3*(min(f,7-f)+min(r,7-r))-6)
M=100000
T={};L={};N=[0];B=10000;D=[0]
def C(b,w,q,p,P,c,o):
 a=0
 for d in W[p]:
  m,l=J[q][d]
  if l<0 or b[l]:continue
  x=b[m]
  if x and (x-1)//2!=w:
   a=1;b[m]=0;b[q]=0;b[l]=p
   if p&1 and l//4==7*(p==1):o.append((P+(l,),c+((m,x),)))
   else:C(b,w,l,p,P+(l,),c+((m,x),),o)
   b[m]=x;b[q]=p;b[l]=0
 if not a and len(P)>1:o.append((P,c))
def G(b,w):
 o=[]
 for q in range(32):
  p=b[q]
  if p and (p-1)//2==w:C(b,w,q,p,(q,),(),o)
 if o:return o
 for q in range(32):
  p=b[q]
  if p and (p-1)//2==w:
   for d in W[p]:
    t=S[q][d]
    if t>=0 and not b[t]:o.append(((q,t),()))
 return o
def V(b,w):
 s=0;n=0
 for q in range(32):
  p=b[q]
  if p:
   n+=1
   if p==1:s+=100+P[q]
   elif p==2:s+=175+K[q]
   elif p==3:s-=100+P[31-q]
   else:s-=175+K[31-q]
 s+=int(s*(24-n)/96)
 return s if w==0 else -s
def Z(b,w,q,a,e,p,g):
 N[0]+=1
 if N[0]>=B:D[0]=1;return 0
 if q>=40:return 0
 v=V(b,w)
 if v>=e:return e
 if v>a:a=v
 O=G(b,w)
 if not O:return -M+p
 if not O[0][1]:return a
 for m in O:
  cr=Dm(b,m)
  s=-Z(b,1-w,0,-e,-a,p+1,g)
  Um(b,m,cr)
  if D[0]:return 0
  if s>a:
   a=s
   if a>=e:break
 return a
def Dm(b,m):
 P,c=m;pc=b[P[0]]
 for x,_ in c:b[x]=0
 b[P[0]]=0;cr=0
 if pc&1 and P[-1]//4==7*(pc==1):pc+=1;cr=1
 b[P[-1]]=pc;return cr
def Um(b,m,cr):
 P,c=m;pc=b[P[-1]]
 if cr:pc=1 if pc==2 else 3
 b[P[-1]]=0;b[P[0]]=pc
 for x,v in c:b[x]=v
def Y(b,w,q,d,a,e,p,g):
 N[0]+=1
 if N[0]>=B:D[0]=1;return 0
 if q>=40:return 0
 k=(bytes(b),w,q);t=T.get(k)
 if d>0 and g+p<400 and t and t[0]>=d:
  _,f,s,_=t
  if f==0 or(f==1 and s>=e)or(f==2 and s<=a):return s
 O=G(b,w)
 if not O:return -M+p
 if g+p>=400:return 0
 if d<=0:
  if O[0][1]:return Z(b,w,q,a,e,p,g)
  return V(b,w)
 tm=t[3] if t else None
 def o(m):
  s=0
  if m==tm:s+=100000
  s+=len(m[1])*1000
  pc=b[m[0][0]]
  if pc&1 and m[0][-1]//4==7*(pc==1):s+=500
  if L.get(p)==m:s+=100
  return -s
 O.sort(key=o)
 bs=-M-1;bm=O[0];a0=a
 for m in O:
  cr=Dm(b,m)
  s=-Y(b,1-w,0 if m[1] else q+1,d-1,-e,-a,p+1,g)
  Um(b,m,cr)
  if D[0]:return 0
  if s>bs:bs=s;bm=m
  if s>a:
   a=s
   if a>=e:
    if not m[1]:
     L[p]=m
    break
 T[k]=(d,0 if bs>a0 and bs<e else 1 if bs>=e else 2,bs,bm)
 return bs
def X(b,w,q,g):
 O=G(b,w)
 if len(O)==1:return O[0]
 bm=O[0];bs=0
 for d in range(1,65):
  N[0]=0;D[0]=0;a=-M-1;sc=[]
  for m in O:
   cr=Dm(b,m)
   s=-Y(b,1-w,0 if m[1] else q+1,d-1,-M-1,-a,1,g)
   Um(b,m,cr)
   if D[0]:break
   sc.append((s,m))
   if s>a:a=s
  if D[0]:break
  sc.sort(key=lambda x:-x[0]);bs,bm=sc[0];O=[m for _,m in sc]
  if bs>=M-200:break
 return bm
def post(p,y):
 r=R.Request(U+p,json.dumps(y).encode(),{"content-type":"application/json"})
 try:
  with R.urlopen(r) as s:return json.load(s)
 except Exception as e:sys.exit(f"{p}: {e}")
def choose(pos,legal,plies):
 f=pos.split();b=[0]*32
 for i,c in enumerate(f[0]):b[i]=".bBwW".index(c)
 w=0 if f[1]=='b' else 1;T.clear();L.clear()
 return "".join(F[(q%4)*2+(q//4)%2]+str(q//4+1) for q in X(b,w,int(f[2]),plies)[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:m=choose(g["position"],g["legal_moves"],g.get("plies",0))
  except Exception:m=g["legal_moves"][0]
  try:g=post("/move",{"game":g["game"],"move":m})
  except SystemExit:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
