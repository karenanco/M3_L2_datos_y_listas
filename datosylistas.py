##DATOS Y LISTAS

a = [5,1,4,9,0]
b = range(3,10) + range(20,23)
c = [[1,2], [3,4,5],[6,7]]
d = ['perro', 'gato', 'jirafa', 'elefante']
e = ['a', a, 2 * a]

# a[2] resultado: 4
print(a[2])

# b[9] resultado: 22
print(b[9]) 

# c[1][2] resultado: 5
print(c[1][2])

# e[0] == e[1] resultado: falso
print(e[0] == e[1])

# len(c) resultado: 3
print(len(c))

# len(c[0]) resultado: 2
print(len(c[0]))

# len(e) resultado: 3
print(len(e))

# c[-1] resultado: [6,7]
print(c[-1]) 

# c[-1][+1] resultado: 7
print(c[-1][+1])

# c[2:] + d[2:] resltado: [[6,7], 'jirafa','elefante']
print(c[2:] + d[2:]) 

# a[3:10] resultado: [9,0]
print(a[3:10]) 

# a[3:10:2] resultado: [9]
print(a[3:10:2])

# d.index('jirafa') resultado: 2
print(d.index('jirafa')) 

# e[c[0][1]].count(5) resultado: 2
print(e[c[0][1]].count(5))

# sorted(a)[2] resultado: 4
print(sorted(a)[2])

# complex(b[0], b[1]) resultado: (3+4j)
print(complex(b[0], b[1]))
