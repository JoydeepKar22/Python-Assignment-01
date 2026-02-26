#d = {i: i**2 if i%2==0 else i**3 for i in range(1,101)}
#print(d)

#ord and chr

inp = 'Hai HeLLO'
d = {i:ord(i) for i in inp if i.isupper() }
print(d)

