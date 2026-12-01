import json,os,urllib.request as U
R=[(i>>2,2*(i&3)+((i>>2)&1))for i in range(32)]
X={q:i for i,q in enumerate(R)}
N=[chr(97+c)+str(r+1)for r,c in R]
M=[X[(7-r,7-c)]for r,c in R]
D=((1,-1),(1,1),(-1,-1),(-1,1))
ST=[[X.get((r+a,c+b),-1)for a,b in D]for r,c in R]
T=[[sum((v>>j&1)<<M[p*8+j]for j in range(8))for v in range(256)]for p in range(4)]
L=lambda x:x.bit_length()-1
def mr(x):return T[0][x&255]|T[1][x>>8&255]|T[2][x>>16&255]|T[3][x>>24]
def fl(S):return(mr(S[2]),mr(S[3]),mr(S[0]),mr(S[1]))
RB=(5,3,6,10,15,21,28,0);DA=(0,1);DB=(0,1,2,3)
PM=[RB[r]for r,c in R]
PK=[(min(r,7-r)+min(c,7-c))*2 for r,c in R]
KV=275
def _pm(m,t,ds,o,mi=0):
 s=0
 while m:
  z=m&-m;q=L(z);m^=z;s+=t[M[q]]if mi else t[q]
  for k in ds:
   u=ST[q][k]
   if u>=0 and not o>>u&1:s+=3
 return s
def ev(S):
 a,b,c,d=S;o=a|b|c|d
 s=100*(a.bit_count()-c.bit_count())+KV*(b.bit_count()-d.bit_count())+_pm(a,PM,DA,o)+_pm(b,PK,DB,o)-_pm(c,PM,(2,3),o,1)-_pm(d,PK,DB,o,1)
 if(t:=o.bit_count())<22 and s:s+=s*(22-t)//22
 return s+5
def _cp(S,q,k,pa,v,out):
 a,b,c,d=S;o=a|b|c|d;e=c|d;x=False
 for g in DB if k else DA:
  md=ST[q][g];ln=ST[md][g]if md>=0 else-1
  if ln<0 or not e>>md&1 or o>>ln&1:continue
  x=True;bl=1<<ln;nc=c&~(1<<md);nd=d&~(1<<md);w=v+(KV if d>>md&1 else 100)
  if k:_cp((a,b^(1<<q)|bl,nc,nd),ln,True,pa+(ln,),w,out)
  elif ln>=28:out.append((pa+(ln,),(a^(1<<q),b|bl,nc,nd),w))
  else:_cp((a^(1<<q)|bl,b,nc,nd),ln,False,pa+(ln,),w,out)
 if not x and len(pa)>1:out+=[(pa,S,v)]
def moves(S):
 a,b,c,d=S;o=a|b|c|d;out=[]
 for m,kg in((a,0),(b,1)):
  while m:
   z=m&-m;q=L(z);m^=z
   for g in DB if kg else DA:
    md=ST[q][g];ln=ST[md][g]if md>=0 else-1
    if ln>=0 and(c|d)>>md&1 and not o>>ln&1:_cp(S,q,kg,(q,),0,out);break
 if out:return out,True
 res=[]
 for m,ds,kg in((a,DA,0),(b,DB,1)):
  while m:
   z=m&-m;q=L(z);m^=z
   for g in ds:
    t=ST[q][g]
    if t>=0 and not o>>t&1:
     if kg:res.append(((q,t),(a,b^z|(1<<t),c,d),0))
     elif t>=28:res.append(((q,t),(a^z,b|(1<<t),c,d),0))
     else:res.append(((q,t),(a^z|(1<<t),b,c,d),0))
 return res,False
INF=10**7;TT={};nd=0
class Ab(Exception):pass
def se(S,dp,al,be,pl,nc):
 global nd;nd+=1
 if nd>CE or nd&511<1 and os.times()[4]>DL:raise Ab
 if nc>=40:return 0
 if dp<=0:
  mv,ic=moves(S)
  if not mv:return-99999+pl
  if not ic:
   e=ev(S)
   return e*(48-nc)//48 if e>0 and nc else e
  tp=None
 else:
  en=TT.get(S);tp=en[3]if en else None
  if en and en[0]>=dp:
   if en[2]==0:return en[1]
   if en[2]==1 and en[1]>al:al=en[1]
   elif en[2]==2 and en[1]<be:be=en[1]
   if al>=be:return en[1]
  mv,ic=moves(S)
  if not mv:return-99999+pl
 mv.sort(key=lambda it:-(it[2]*4+((tp==it[0])<<22)))
 bs=-INF;bp=mv[0][0];a0=al;cn=0 if ic else nc+1
 for i,(p,S2,_v)in enumerate(mv):
  C=fl(S2)
  if i==0:
   sc=-se(C,dp-1,-be,-al,pl+1,cn)
  else:
   r=1 if dp>=3 and i>=3 and not ic else 0
   sc=-se(C,dp-1-r,-al-1,-al,pl+1,cn)
   if sc>al and r:sc=-se(C,dp-1,-al-1,-al,pl+1,cn)
   if al<sc<be:sc=-se(C,dp-1,-be,-al,pl+1,cn)
  if sc>bs:bs=sc;bp=p
  if sc>al:al=sc
  if al>=be:break
 if dp>0:TT[S]=(dp,bs,(bs>=be)+2*(bs<=a0),bp)
 return bs
def choose_move(pos):
 global nd,CE,DL
 bd,sd,nc=pos.split();V=[0]*4
 for i,ch in enumerate(bd):
  if ch!=".":V["bBwW".index(ch)]|=1<<i
 fd=sd=="w";S=fl(tuple(V))if fd else tuple(V)
 CE=55000<<(2 if(t:=32-bd.count("."))<=6 else 1 if t<=10 else 0)
 mv,ic=moves(S)
 path=mv[0][0]
 if len(mv)>1:
  TT.clear();nd=0;DL=os.times()[4]+.25
  od=mv;cn=0 if ic else int(nc)+1
  try:
   for dp in range(64):
    al=-INF;bs=-INF
    for p,S2,_v in od:
     sc=-se(fl(S2),dp-1,-INF,-al,1,cn)
     if sc>bs:bs=sc;path=p
     if sc>al:al=sc
    od.sort(key=lambda x:x[0]!=path)
  except Ab:pass
 if fd:path=tuple(M[s]for s in path)
 return"".join(N[s]for s in path)
if __name__=="__main__":
 u=os.getenv("MAKEFUN_ENV_URL")
 def P(r,o):
  return json.loads(U.urlopen(U.Request(u+r,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})).read())
 g=P("/game",{})
 while(s:=g.get("status"))!="done":
  g=P("/move",{"game":g["game"],"move":choose_move(g["position"])})if s=="your_move"else P("/game",{})
