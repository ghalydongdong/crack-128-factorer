import os,sys
from math import gcd
SMALL=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
PRIMORIAL=1
for _p in SMALL: PRIMORIAL*=_p
BASES=(2,325,9375,28178,450775,9780504,1795265022)
def is_prime(n):
    if n<2: return False
    if n<100: return n in SMALL
    if gcd(n,PRIMORIAL)>1: return False
    d=n-1; s=(d&-d).bit_length()-1; d>>=s
    for a in BASES:
        a%=n
        if a==0: continue
        x=pow(a,d,n)
        if x==1 or x==n-1: continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    if n%3==0: return 3
    c=1
    while True:
        y=c+1; r=1; q=1; g=1; m=256
        while g==1:
            x=y
            for _ in range(r): y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                for _ in range(min(m,r-k)):
                    y=(y*y+c)%n
                    q=q*(x-y if x>y else y-x)%n
                g=gcd(q,n); k+=m
            r<<=1
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n
                g=gcd(x-ys if x>ys else ys-x,n)
        if g!=n: return g
        c+=1
def factor(n,out):
    # strip small factors via primorial gcd first
    g=gcd(n,PRIMORIAL)
    if g>1:
        for p in SMALL:
            while n%p==0:
                out.append(p); n//=p
            if n==1: return
    stack=[n]
    while stack:
        n=stack.pop()
        if n==1: continue
        if is_prime(n): out.append(n); continue
        d=rho(n)
        stack.append(d); stack.append(n//d)
def solve_one(n):
    out=[]; factor(n,out); out.sort(); return out
def main():
    try: names=os.listdir("/input")
    except OSError: names=[]
    if names:
        name=sorted(names)[0]
        data=open("/input/"+name,"rb").read().split()
        out_path="/output/"+(name[:-3] if name.endswith(".in") else name)+".out"
    else:
        data=sys.stdin.buffer.read().split(); out_path=None
    if not data:
        text=""
    else:
        nums=list(map(int,data)); count=nums[0]; vals=nums[1:1+count]
        cache={}; lines=[]
        for v in vals:
            r=cache.get(v)
            if r is None:
                r=' '.join(map(str,solve_one(v))); cache[v]=r
            lines.append(r)
        text="\n".join(lines)+"\n" if lines else ""
    if out_path:
        os.makedirs("/output",exist_ok=True)
        with open(out_path,"w") as f: f.write(text)
    else: sys.stdout.write(text)
if __name__=="__main__": main()
