import turtle
import random
import numpy 
import scipy as sp
import tkinter as tk

import sys

if len(sys.argv) < 2:
    print("Uso: python saludo.py <nombre>")
    sys.exit(1)

modulo1 = sys.argv[1]

print(modulo1)

dd = dir(eval(modulo1))

print(dd)

print('\n ----------------------------- \n')

for ss in dd:
  ss = ss.replace('\n','')
  if ss[0] != '_':
    print('=================' + ss)
    print(help(eval(modulo1+'.'+ss)))






