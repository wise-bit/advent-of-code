p=lambda s,t=0:max([t:=t+("roygbv".index(x)-t-1)%6+1 for x in s],default=0)
print(p(l:=open('2').read()),p(sorted(l,key="rvbgyo".index)))