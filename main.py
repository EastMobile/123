f = open('input.txt')
fo = open('output.txt', 'w')
d={}
a=[]
for i in f:
    i = i.strip().split()
    if len(i)==2:
        for j in i:
            d[i[1]]=i[0]
            d[i[0]]=i[1]
    a.append(i)

print(d, file=fo)
print(a, file=fo)
fo.close()
