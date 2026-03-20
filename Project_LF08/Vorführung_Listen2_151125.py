meineliste1 = [100,2,39,4,5,6,7,89]
print(meineliste1)

meineliste2 = ['Jan', 444, 'Anas','Theo']
print(meineliste2)

meineliste2.append('Enrico')
print(meineliste2)

print(len(meineliste2))
meineliste2.append(('Sebastian'))
print(meineliste2)
print(meineliste2.pop(2))
print(meineliste2)

print(meineliste2[2])

# meineliste2.extend(meineliste1)
# print(meineliste2)

meineliste2.append(meineliste1)
print(meineliste2)
meineliste2.reverse()
print(meineliste2)

meineliste1.sort()
print(meineliste1)

meineliste1.insert(5,50)
print(meineliste1)

meineliste1.clear()
print(meineliste1)

