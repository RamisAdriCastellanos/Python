l=["H","o","l","a"]
print("".join(l))








"""
y=[1,2,1,3,2,4,1,5,7,6,10,7,4,8,9,11]
r=y.copy()
print(r)
r[0]="A"
print(y)
"""









"""
print(y.count(7))
y.sort()
print(y)
y.reverse()
print(y)
"""






"""
y = list()

for i in range(10):
    y.append(int(input("Número: ")))
r=list()
for i in range(0,len(y),2):
    r.append(abs(y[i]-y[i+1]))
print(r)
"""






"""
sumap, sumas = 0, 0

for i, e in enumerate(y):
    if i % 2 == 1:
        sumas = sumas + e
    else:
        sumap = sumap + e

print("La suma dels parells és {} i dels senars és {}".format(sumap, sumas))

"""





"""for i in range(10):
    if y[i]%2==0 and y[i]!=6:
        print(y[i])
for e in y:
    print(e)
for i in range(len(y)):
    print(y[i])
for i,e in enumerate(y):
    print("index {} - valor {}".format(i, e))

l=list()
l.append(3)
l.extend([1,3,5])
print(l)
m=list()
m.extend([2,4,6])
l.insert(0,10)
l[len(l)-2:] = [4,4]
print(l)
x=[1,2,3,4,5]
del x[0]
print(x)
x.remove(2)
print(x)
x.pop(1)
print(x)
"""