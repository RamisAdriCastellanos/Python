
y = [1, 2, 3, 4, 5, 6, 7, 8]
r = [1, 2, 3, 4, 5, 4, 3, 2, 13, 4, 5, 7, 8]

repetits = []
for element in r:
	if  r.count(element) > 1 and element not in repetits:
		repetits.append(element)

print(r)
print(repetits)