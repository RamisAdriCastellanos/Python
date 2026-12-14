""""
l=list()
for i in range(10):
    num=int(input("Introdueix un numero: "))
    l.append(num)
l_senars=[]
for i in l:
    if i%2!=0:
        l_senars.append(i)
print("Llista:", l)
print("Llista senars:", l_senars)


l=[]
i=0
while i<10:
    num=int(input("Introdueix un numero: "))
    l.append(num)
    i+=1
l_senars=[]
i=0
while i<len(l):
    if l[i]%2!=0:
        l_senars.append(l[i])
    i+=1
print("Llista:", l)
print("Llista senars:", l_senars)
"""

l=list()
for i in range(10):
    num=int(input("Introdueix un numero: "))
    l.append(num)
i=0
while i<len(l) and l[i]<10:
    print(l[i])
    i+=1