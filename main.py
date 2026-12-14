import os
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];t=open(I+'/'+f).read().split();p=1;a=''
while p<len(t):
 R,C=map(int,t[p:p+2]);p+=2;W=C+2;h='#'*-~W
 g=h+'##'.join(t[p:p+R])+h;p+=R
 s=g.find('S');e=g.find('E');d={s:0};q=[s]
 for x in q:
  if x==e:break
  for y in x-1,x+1,x-W,x+W:
   if y not in d and g[y]!='#':d[y]=d[x]+1;q+=y,
 a+=f'{d.get(e,-1)}\n'
os.makedirs(O,exist_ok=1)
open(O+'/'+f[:-2]+'out','w').write(a)
