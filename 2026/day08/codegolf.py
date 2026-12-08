a,b,c="cwnfmhvt",1346,16
l=len(a)
z=lambda i:a[i]if i<l else z(l+(p:=int((8*(i-l)+1)**.5-1)//2)*(p+5)//2-i)
p=lambda b:"".join(map(z,range(b,b+c)))
print(p(b),p(b+10**14))