s = 'hit is a college'
s1 = s.split()

s1 = [word for word in s1 if word[0].lower() in 'aeiou']

print(s1)