import json,os,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL")or os._exit(1)
F="abcdefgh"
X=lambda i:(i%4)*2+i//4%2
N=[[(lambda a,b:a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 and not(a+b)%2 else -1)(i//4+dr,X(i)+df)for i in range(32)]for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))]
M=[i//4*8+(3-abs(X(i)-3.5))*2 for i in range(32)]
K=[(3-abs(X(i)-3.5))*3 for i in range(32)]
T={};L=[[0]*2 for _ in[0]*64];H={};C=0;W=275
D=lambda e,t:t//4==7-e*7
class A(Exception):pass
def I(n):a=ord(n[0])-97;b=ord(n[1])-49;return b*4+(a-b%2)//2
def P(p,b):return json.load(u.urlopen(u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
def B(p):
 q=[0,0,0,0]
 for i,c in enumerate(p[:32]):
  if c!=".":q["bBwW".index(c)]|=1<<i
 return q
def V(q,g,z):
 m=q if z else 31-q;return((W+K[m])if g else 100+M[m])*(z*2-1)
def U(a,b,c,d,e,f,g,h,j):
 q=[a,b,c,d];o=0 if e else 2
 q[o+j]=(q[o+j]&~(1<<f))|(1<<h)
 q[3-o-((q[2-o]>>g)&1)]&=~(1<<g)
 return q[0],q[1],q[2],q[3]
def J(a,b,c,d,e,f,g,h,j,k,l,m):
 n=False;o=(0,1,2,3)if g else((0,1),(2,3))[e^1]
 for q in o:
  x=N[q][f]
  if x<0 or not(l>>x)&1:continue
  t=N[q][x]
  if t<0 or(m>>t)&1:continue
  if not g and D(e,t):k.append((h[0],t,j|(1<<x),True,h+(t,)));n=True;continue
  z=U(a,b,c,d,e,f,x,t,g);n=True
  J(*z,e,t,g,h+(t,),j|(1<<x),k,z[2*e]|z[2*e+1],z[0]|z[1]|z[2]|z[3])
 if not n and j:k.append((h[0],h[-1],j,False,h))
def G(a,b,c,d,e):
 f,g=(a,b)if e else(c,d);o=a|b|c|d;r=[];x=f|g
 while x:
  l=x&-x;s=l.bit_length()-1;x^=l;J(a,b,c,d,e,s,(g>>s)&1,(s,),0,r,o^(f|g),o)
 if r:return r
 x=f|g
 while x:
  l=x&-x;s=l.bit_length()-1;x^=l;y=(g>>s)&1;w=(0,1,2,3)if y else((0,1),(2,3))[e^1]
  for q in w:
   t=N[q][s]
   if t>=0 and not(o>>t)&1:r.append((s,t,0,(not y)and D(e,t),(s,t)))
 return r
def Y(a,b,c,d,e,f,s):
 g,h,j,k,_=f;q=[a,b,c,d];o=0 if e else 2
 y=bool((q[o+1]>>g)&1);q[o]&=~(1<<g);q[o+1]&=~(1<<g);q[o+(y or k)]|=1<<h
 t=j
 while t:
  l=t&-t;n=l.bit_length()-1;s-=V(n,(q[3-o]>>n)&1,e^1);t^=l
 q[2-o]&=~j;q[3-o]&=~j
 return q[0],q[1],q[2],q[3],s+V(h,y or k,e)-V(g,y,e)
def O(m,t,p):
 def z(v):
  s=H.get(v[:2],0)
  if t and v[:4]==t[:4]:s+=100000
  if v[2]:s+=1000+v[2].bit_count()*100
  if v[3]:s+=500
  if v[:4]==L[p][0]:s+=800
  elif v[:4]==L[p][1]:s+=700
  return-s
 return sorted(m,key=z)
def N_():
 global C
 C+=1
 if C>20000:raise A
def Q(a,b,c,d,e,f,g,h,j,s):
 N_()
 m=G(a,b,c,d,e)
 if not m:return-9e5+j
 v=s if e else-s
 if v>=g:return g
 if v>f:f=v
 if h<=0:return f
 m=[x for x in m if x[2]]
 if not m:return f
 m.sort(key=lambda x:-x[2].bit_count())
 for y in m:
  z=Y(a,b,c,d,e,y,s);v=-Q(*z[:4],e^1,-g,-f,h-1,j+1,z[4])
  f=max(f,v)
  if f>=g:return g
 return f
def R(a,b,c,d,e,f,g,h,j,s):
 N_()
 y=a|b<<32|c<<64|d<<96|e<<128
 n=T.get(y);t=None
 if n and n[0]>=f:
  fl,v,t=n[1:]
  if fl==0:return v
  if fl==1 and v>g:g=v
  elif fl==2 and v<h:h=v
  if g>=h:return v
 m=G(a,b,c,d,e)
 if not m:return-9e5+j
 if f<=0:return Q(a,b,c,d,e,g,h,12,j,s)
 m=O(m,t,j)
 w=-10**6;o=None;x=g
 for v in m:
  z=Y(a,b,c,d,e,v,s);q=-R(*z[:4],e^1,f-1,-h,-g,j+1,z[4])
  if q>w:w=q;o=v
  g=max(g,q)
  if g>=h:
   if not v[2]:
    if L[j][0]!=v[:4]:L[j][1]=L[j][0];L[j][0]=v[:4]
    H[v[:2]]=H.get(v[:2],0)+f*f
   break
 q=0 if w>x and w<h else(1 if w>=h else 2)
 T[y]=(f,q,w,o)
 return w
def Z(a,b,c,d,e,f):
 global C
 if len(f)==1:return f[0]
 m=[]
 for v in f:
  q=[I(v[i:i+2])for i in range(0,len(v),2)];j=0
  for x,y in zip(q,q[1:]):
   if abs(x//4-y//4)==2:
    r=(x//4+y//4)//2;t=(X(x)+X(y))//2;j|=1<<(r*4+(t-r%2)//2)
  g,h=q[0],q[-1];y=(b if e else d)>>g&1
  m.append((g,h,j,(not y)and D(e,h),tuple(q)))
 o=m[0];C=0;s=0
 for q,v in zip((a,b,c,d),range(4)):
  while q:
   l=q&-q;s+=V(l.bit_length()-1,v&1,v<2);q^=l
 for k in range(1,13):
  try:
   p=[]
   for v in m:
    z=Y(a,b,c,d,e,v,s);p.append((-R(*z[:4],e^1,k-1,-10**6,10**6,1,z[4]),v))
   o=max(p)[1]
  except A:break
  if C>20000:break
 return"".join(F[X(i)]+str(i//4+1)for i in o[4])
while(g:=P("/game",{}))["status"]>"done":
 while g["status"]=="your_move":
  a,b,c,d=B(g["position"]);g=P("/move",{"game":g["game"],"move":Z(a,b,c,d,g["colour"]<"c",g["legal_moves"])})
