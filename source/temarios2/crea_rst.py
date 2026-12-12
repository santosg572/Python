import sys
 
print( "Número de parámetros: ", len(sys.argv))
print( "Lista de argumentos: ", sys.argv)

file = sys.argv[1]
fil = open(file+'.txt', 'r')
todos = fil.readlines()

filo = open(file+'.rst', 'w')

filo.write(todos[0])
filo.write(todos[1])
filo.write(todos[2])

datos = todos[3:]

for ss in datos:
  filo.write(ss)
  filo.write('\n')

filo.close()



