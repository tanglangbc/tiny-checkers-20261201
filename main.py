import json,os,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
R=[s//4 for s in range(32)]
C=[s%4*2+(s//4&1)for s in range(32)]
G=[chr(97+C[s])+str(R[s]+1)for s in range(32)]
V=[0,0,2,4,7,11,16,0]
PM=[V[R[s]]+(3 if 2<=R[s]<6 and 2<=C[s]<6 else 0)-(C[s]in(0,7))+(8 if R[s]==0 and C[s]in(2,6)else 4 if R[s]==0 and C[s]==4 else 0)for s in range(32)]
PK=[3*(min(C[s],7-C[s])+min(R[s],7-R[s]))-6 for s in range(32)]
def T(s,a,b):
 r=s//4+a;c=s%4*2+(s//4&1)+b
 return r*4+(c-(r&1))//2 if 0<=r<8 and 0<=c<8 else-1
E=[(-1,-1),(-1,1),(1,-1),(1,1)]
S=[[T(s,a,b)for a,b in E]for s in range(32)]
J=[[T(s,2*a,2*b)for a,b in E]for s in range(32)]
TT={};KI=[0]*64;HI=[0]*2048;O=0;D=0
Z=[];Y=set()
def ch(v,fo,oc,pa,cp,kg,t):
 if not kg and R[v]==7-7*t:
  o=pa[0]|v<<5|1024
  if(o,cp)not in Y:Y.add((o,cp));Z.append((o,cp,pa))
  return
 g=0
 for d in(range(4)if kg else(2,3)if t==0 else(0,1)):
  m=S[v][d];l=J[v][d]
  if m>=0 and fo>>m&1 and l>=0 and not oc>>l&1:g=1;ch(l,fo^1<<m,oc^1<<v^1<<l,pa+(l,),cp^1<<m,kg,t)
 if not g:
  o=pa[0]|v<<5
  if(o,cp)not in Y:Y.add((o,cp));Z.append((o,cp,pa))
def gen(b,w,k,t):
 o=b|w;f=b if t else w;m=w if t else b;Z.clear();Y.clear()
 while m:
  x=m&-m;s=x.bit_length()-1;m^=x;kg=k>>s&1
  for d in(range(4)if kg else(2,3)if t==0 else(0,1)):
   j=S[s][d];l=J[s][d]
   if j>=0 and f>>j&1 and l>=0 and not o>>l&1:ch(l,f^1<<j,o^1<<s^1<<l,(s,l),1<<j,kg,t)
 if Z:return Z[:]
 m=w if t else b
 while m:
  x=m&-m;s=x.bit_length()-1;m^=x;kg=k>>s&1
  for d in(range(4)if kg else(2,3)if t==0 else(0,1)):
   g=S[s][d]
   if g>=0 and not o>>g&1:Z.append((s|g<<5|(1024 if not kg and R[g]==7-7*t else 0),0,(s,g)))
 return Z[:]
def ap(b,w,k,t,q,c,cp):
 f=c&31;g=c>>5&31
 if t:w^=1<<f;b&=~cp;w|=1<<g
 else:b^=1<<f;w&=~cp;b|=1<<g
 k=k&~(1<<f)|((1<<g)if c>>10&1 or k>>f&1 else 0)
 return b,w,k,1-t,0 if cp else q+1
def e(b,w,k,t):
 s=0;n=0;m=b
 while m:
  x=m&-m;i=x.bit_length()-1;m^=x;s+=130+PK[i]if k>>i&1 else 100+PM[i];n+=1
 m=w
 while m:
  x=m&-m;i=x.bit_length()-1;m^=x;s-=130+PK[i]if k>>i&1 else 100+PM[31-i];n+=1
 s+=int(s*(24-n)/96)
 return s if t==0 else-s
def f(d,a,be,p,b,w,k,t,q):
 global O
 O+=1
 if D and O>12000:raise KeyError
 if q>=40:return 0
 y=b|w<<32|k<<64|t<<96|q<<97
 en=TT.get(y);tm=0;tc=0
 if en:
  ed,es,ef,em,ec=en
  if ed>=d:
   s=es
   if s>99000:s-=p
   elif s<-99000:s+=p
   if ef==0:return s
   if ef==1 and s>=be:return s
   if ef==2 and s<=a:return s
   if ef==1 and s>a:a=s
   if ef==2 and s<be:be=s
  tm=em;tc=ec
 mv=gen(b,w,k,t)
 if not mv:return p-100000
 if d<=0 and not mv[0][1]:return e(b,w,k,t)
 mv.sort(key=lambda m:((m[0]==tm)*(m[1]==tc),m[1].bit_count(),m[0]==KI[p],HI[t*1024+(m[0]&1023)]),reverse=True)
 ao=a;bs=-1000000;bm=0;bc=0
 for c,cp,pa in mv:
  nb,nw,nk,nt,nq=ap(b,w,k,t,q,c,cp)
  s=-f(d-1,-be,-a,p+1,nb,nw,nk,nt,nq)
  if s>bs:bs=s;bm=c;bc=cp
  if s>a:a=s
  if a>=be:
   if not cp:KI[p]=c;HI[t*1024+(c&1023)]+=d*d+1
   break
 fl=0 if ao<bs<be else 1 if bs>=be else 2
 TT[y]=(d,bs+p if bs>99000 else bs-p if bs<-99000 else bs,fl,bm,bc)
 return bs
def root(b,w,k,t,q):
 global O,D
 mv=gen(b,w,k,t)
 mv.sort(key=lambda m:(-m[1].bit_count(),-(m[0]>>10)))
 bm=mv[0];O=0
 for d in range(17):
  D=d
  try:
   sc=[];a=-1000000;ib=mv[0]
   for c,cp,pa in mv:
    nb,nw,nk,nt,nq=ap(b,w,k,t,q,c,cp)
    s=-f(d-1,-1000000,-a,1,nb,nw,nk,nt,nq)
    sc.append((s,c,cp,pa))
    if s>a:a=s;ib=(c,cp,pa)
   bm=ib;sc.sort(key=lambda x:-x[0]);mv=[(c,cp,pa)for s,c,cp,pa in sc]
  except KeyError:break
 return bm
def post(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode())
 return json.loads(u.urlopen(r).read())
g=post('/game',{})
while g.get('status')!='done':
 if g.get('status')=='your_move':
  p=g['position'].split();B=W=K=0
  for i,c in enumerate(p[0]):
   if c=='b':B|=1<<i
   elif c=='B':B|=1<<i;K|=1<<i
   elif c=='w':W|=1<<i
   elif c=='W':W|=1<<i;K|=1<<i
  t=0 if p[1]=='b' else 1;lg=g['legal_moves']
  if len(lg)==1:mv=lg[0]
  else:
   c,cp,pa=root(B,W,K,t,int(p[2]));mv=''.join(G[x]for x in pa)
   if mv not in lg:mv=lg[0]
  g=post('/move',{'game':g['game'],'move':mv})
 else:g=post('/game',{})
