import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r)as x:return json.load(x)
R=[(i//4,(i%4)*2+(i//4)%2)for i in range(32)]
def S(r,f):return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
N=[[(S(r+a,f+b),S(r+2*a,f+2*b))for a,b in D]for r,f in R]
M=[2,2,2,2,0,0,0,0,0,1,1,0,1,2,2,1,2,3,3,2,3,5,5,3,5,8,8,5,12,12,12,12]
K=[0,1,1,0,1,2,2,1,2,3,3,2,3,4,4,3,3,4,4,3,2,3,3,2,1,2,2,1,0,1,1,0]
def V(b):
 t=0;c=0
 for i,p in enumerate(b):
  if p==1:t+=100+M[i];c+=1
  elif p==2:t+=170+K[i];c+=1
  elif p==-1:t-=100+M[31-i];c+=1
  elif p==-2:t-=170+K[31-i];c+=1
 return t+t*max(0,12-c)*4//100
def C(b,s,i,p,o):
 a=b[i];g=range(4)if abs(a)==2 else range(2)if s>0 else range(2,4);j=0
 for d in g:
  q,l=N[i][d]
  if l>=0 and b[q]and(b[q]>0)!=(s>0)and not b[l]:
   b[i]=0;b[l]=a;v=b[q];b[q]=0;r=l//4
   if(a==1 and r==7)or(a==-1 and r==0):o.append(p+(l,))
   elif not C(b,s,l,p+(l,),o):o.append(p+(l,))
   b[i]=a;b[l]=0;b[q]=v;j=1
 return j
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and(p>0)==(s>0):C(b,s,i,(i,),o)
 if o:return o
 q=[]
 for i,p in enumerate(b):
  if p and(p>0)==(s>0):
   for d in range(4)if abs(p)==2 else range(2)if s>0 else range(2,4):
    l=N[i][d][0]
    if l>=0 and not b[l]:q.append((i,l))
 return q
def A(b,m):
 b=b[:];p=b[m[0]];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  for q,l in N[a]:
   if l==c:b[q]=0
 b[m[-1]]=p;r=m[-1]//4
 if p==1 and r==7:b[m[-1]]=2
 elif p==-1 and r==0:b[m[-1]]=-2
 return b
class X(Exception):pass
T={};n=[0]
def Q(b,s,a,e):
 n[0]+=1
 if n[0]>20000:raise X
 v=V(b)*s
 if v>=e:return e
 if v>a:a=v
 o=[]
 for i,p in enumerate(b):
  if p and(p>0)==(s>0):C(b,s,i,(i,),o)
 o.sort(key=len,reverse=True)
 for m in o:
  v=-Q(A(b,m),-s,-e,-a)
  if v>=e:return e
  if v>a:a=v
 return a
def F(b,s,d,a,e,y):
 n[0]+=1
 if n[0]>20000:raise X
 if d<=0:return Q(b,s,a,e)
 k=(tuple(b),s);h=T.get(k)
 if h and h[0]>=d:return h[1]
 m=G(b,s)
 if not m:return-99999+y
 m.sort(key=lambda z:-(len(z)-1 if abs(R[z[1]][0]-R[z[0]][0])==2 else 0))
 if h and h[2]in m:m.remove(h[2]);m.insert(0,h[2])
 w=-999999;z0=m[0]
 for z in m:
  v=-F(A(b,z),-s,d-1,-e,-a,y+1)
  if v>w:w=v;z0=z
  if w>a:a=w
  if a>=e:break
 T[k]=(d,w,z0)
 return w
def B(b,s,ms):
 if len(ms)==1:return ms[0]
 T.clear();r=ms[0]
 for d in range(1,11):
  n[0]=0
  try:
   a=-999999;c=r
   for m in[r]+[z for z in ms if z!=r]:
    v=-F(A(b,m),-s,d-1,-999999,-a,1)
    if v>a:a=v;c=m
   r=c
  except X:break
 return r
def I(x):
 f=ord(x[0])-97;r=int(x[1])-1
 return r*4+(f-r%2)//2
def O(p):return tuple(I(p[i:i+2])for i in range(0,len(p),2))
def J(m):return ''.join(chr(97+R[i][1])+str(R[i][0]+1)for i in m)
def Y(p):
 q=p.split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c]for c in q[0]]
 return b,1 if q[1]=='b' else-1
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=Y(g["position"])
  g=P("/move",{"game":g["game"],"move":J(B(b,s,[O(x)for x in g["legal_moves"]]))})
