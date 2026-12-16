n= int(input("introdueix un numero: "))
l=list()
for _ in range(n):
    l.append(input(""))
ll=list()
for e in enumerate(l):
    ll.append(len(e))
print("la paraula {} te una longitud de {}".format(e,len(e)))
nparell,nsenars=0,0
for e in ll:
    if e%2==0:
        nparell+=1
    else:
        nsenars+=1
print("hi ha {} paraules amb parell i {} senar".format(nparell,nsenars))
for e in l:
    if "a" in e or "e" in e or "i" in e or "o" in e or "u" in e:
        print(e)

c=set(l)
if len(c) == len(l):
    print("no hi ha paraules repetides")
else:
    lr=list()
    for e in l:
        if l.count(e) > 1 and e not in lr:
            lr.append(e)
    print(lr)
