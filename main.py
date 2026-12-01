import json,os,sys,urllib.request as ur,urllib.error as ue
U=os.environ.get("MAKEFUN_ENV_URL","")
F="abcdefgh"
S=[];J=[];MP=[];KP=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 S.append(tuple((r+d)*4+((f+c)>>1)if 0<=f+c<8 and 0<=r+d<8 else-1 for c,d in((-1,1),(1,1),(-1,-1),(1,-1))))
 MP.append(5*r+int("00244200"[f])+(6 if r==0 else 0))
 KP.append(8-(abs(2*f-7)+abs(2*r-7))//2)
for q in range(32):J.append(tuple(S[S[q][z]][z]if S[q][z]>=0 else-1 for z in range(4)))
M=(0,100,300,100,300)
N=[0];CP=[20000];T={};K={};H={}
class X(Exception):pass
def G(b,s):
 o=[];w=[]
 for q in range(32):
  p=b[q]
  if p==0 or(p<=2)!=(s==1):continue
  k=p%2==0;d=range(4)if k else range(1-s,3-s)
  b[q]=0;_j(b,s,q,q,k,(),(),o,d);b[q]=p
  for z in d:
   t=S[q][z]
   if t>=0 and b[t]==0:w.append(((q,t),()))
 return o or w
def _j(b,s,a,q,k,p,c,o,d):
 f=0
 for z in d:
  l=J[q][z]
  if l<0 or b[l]:continue
  m=S[q][z];v=b[m]
  if v==0 or(v<=2)==(s==1):continue
  f=1;b[m]=0
  if not k and(l>>2)==7*(s==1):o.append(((a,)+p+(l,),c+(m,)))
  else:_j(b,s,a,l,k,p+(l,),c+(m,),o,d)
  b[m]=v
 if not f and c:o.append(((a,)+p,c))
def P(b,m,s):
 p,q=m;pc=b[p[0]];b[p[0]]=0
 for c in q:b[c]=0
 z=p[-1];b[z]=pc+1 if pc%2 and(z>>2)==7*(s==1)else pc
def V(b,s):
 a=c=d=0
 for q in range(32):
  p=b[q]
  if p==0:continue
  d+=1
  if p<=2:a+=M[p];c+=MP[q] if p==1 else KP[q]
  else:a-=M[p];c-=MP[31-q] if p==3 else KP[31-q]
 return(a+c+a*(24-d)//96)*s
def O(b,s,m,t,y):
 def w(v):
  p,c=v;z=0
  if v==t:z+=1000000
  if c:
   z+=10000
   for q in c:z+=M[b[q]]
   if(p[-1]>>2)==7*(s==1)and b[p[0]]==(1 if s==1 else 3):z+=500
  else:
   if K.get(y)==v:z+=5000
   z+=H.get((p[0],p[-1]),0)
  return -z
 m.sort(key=w)
def C(b,s,D,a,B,y,Q,k):
 N[0]+=1
 if N[0]>CP[0]:raise X
 if Q>=40:return 0
 x=bytes(b);r=(x,s)
 if r in k:return 0
 e=T.get((x,s,Q))
 if e and e[0]>=D:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=B:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 m=G(b,s)
 if not m:return -100000+y
 if D<=0 and not m[0][1]:return V(b,s)
 if D<=-24:return V(b,s)
 O(b,s,m,e[3]if e else None,y);k.add(r);g=-1000000;g2=None;al=a
 for v in m:
  b2=bytearray(b);P(b2,v,s);nq=0 if v[1] else Q+1
  z=-C(b2,-s,D-1,-B,-al,y+1,nq,k)
  if z>g:g=z;g2=v
  if z>al:
   al=z
   if al>=B:
    if not v[1]:
     K[y]=v;j=(v[0][0],v[0][-1]);H[j]=H.get(j,0)+D*D
    break
 k.discard(r)
 if len(T)>200000:T.clear()
 T[(x,s,Q)]=(D,g,2 if g<=a else 1 if g>=B else 0,g2)
 return g
def r(b,s,Q,h):
 N[0]=0;CP[0]=20000 if sum(x>0 for x in b)>10 else 50000
 m=G(b,s)
 if len(m)==1:return m[0],0
 K.clear();H.clear();k=set();B=m[0];S2=-1000000;S3={}
 for D in range(1,33):
  try:
   O(b,s,m,None,0);a=-1000000;cb=None;cs=-1000000;cc={}
   for v in m:
    b2=bytearray(b);P(b2,v,s);nq=0 if v[1] else Q+1
    z=-C(b2,-s,D-1,-1000000,-a,1,nq,k);cc[v]=z
    if z>cs:cs=z;cb=v
    if z>a:a=z
   B=cb;S2=cs;S3=cc
   if cs>=99000:break
  except X:break
 for v,z in S3.items():
  if z>=S2-25 and v!=B:
   b2=bytearray(b);P(b2,v,s)
   if(bytes(b2),-s)not in h:return v,S2
 return B,S2
def Y(o):
 p=o.split()
 return bytearray(".bBwW".index(c)for c in p[0]),1 if p[1]=="b" else-1,int(p[2])
def post(p,d):
 for _ in range(2):
  try:
   q=ur.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
   with ur.urlopen(q,timeout=9)as w:return json.load(w)
  except ue.HTTPError:raise
  except Exception:pass
 raise Exception
def main():
 if not U:sys.exit(1)
 h=set();cg=None
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  if g.get("game")!=cg:cg=g.get("game");T.clear()
  while g.get("status")=="your_move":
   b,s,Q=Y(g["position"]);h.add((bytes(b),s))
   mv,sc=r(b,s,Q,h)
   ms="".join(F[(x&3)*2+((x>>2)&1)]+str((x>>2)+1)for x in mv[0])
   print(g["game"],ms,sc,N[0],file=sys.stderr)
   try:g=post("/move",{"game":g["game"],"move":ms})
   except ue.HTTPError:
    g=post("/game",{})
    if g.get("status")=="your_move":g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if g.get("position"):
    b2,s2,_=Y(g["position"]);h.add((bytes(b2),s2))
if __name__=="__main__":main()
