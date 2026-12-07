from math import prod as p
s=sorted(set(a:=[*map(int,open('1').read().split())]),key=a.count)
print(p(s[-3:]),p(s[:3]))