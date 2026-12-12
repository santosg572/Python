www
===

https://numpy.org/

https://jupyterlab.readthedocs.io/en/latest/

https://en.wikipedia.org/wiki/L-system

pip install sphinx_rtd_theme

https://little-book-of-r-for-multivariate-analysis.readthedocs.io/en/latest/src/multivariateanalysis.html

.. code:: Python

   #!/usr/bin/env python
   # -*- coding: utf-8 -*-
 
   if len(sys.argv) < 2:
       print("Uso: python saludo.py <nombre>")
       sys.exit(1)

   nombre = sys.argv[1]
   print(f"Hola, {nombre}")

.. code:: Python
 
   python -m pip install --upgrade pip

.. code:: Python

   import subprocess

   resultado = subprocess.run(
    ["Rscript", "--vanilla", "mi_script.R", "arg1", "arg2"],
    capture_output=True,
    text=True,
    check=True
   )

   print("Salida de R:\n", resultado.stdout)



