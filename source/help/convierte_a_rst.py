import sys

file = sys.argv[1]

fil = open(file+'.txt', 'r')

fileo = file+'.rst'
filo = open(fileo, 'w')


datos = fil.readlines()

datos = datos[1:]

ss = datos[0]
ss = ss.lstrip()
filo.write(ss)
filo.write('=========================='+'\n\n')

datos = datos[1:]

for ss in datos:
  ss = ss.replace('\n','')
  print(ss)
  if len(ss)> 0:
    if ss[0] != ' ':
      pos = ss.find(" ")
      ss1 = ss[:pos] + '----' + ss[(pos+1):] 
      filo.write('* '+ss1+'\n')
    else:
      filo.write(ss+'\n')
  else:
    filo.write('\n')
filo.close()

