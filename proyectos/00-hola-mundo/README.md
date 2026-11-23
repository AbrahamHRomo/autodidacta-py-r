# 00 — Hola mundo, tres veces

El objetivo no es imprimir "hola". Es **sentir el contraste** entre un lenguaje
compilado con tipos explícitos y dos lenguajes interpretados.

```bash
cd proyectos/00-hola-mundo

gcc -O2 -Wall -Wextra -o hola_c hola.c && ./hola_c
python hola.py
Rscript hola.R
```

Después de correrlos, anotar en este README:

- ¿Cuántas líneas tiene cada uno? c tiene 8, python 7 y R 5
- ¿Dónde se declara el tipo de una variable?Al inicio de cada programa en c y en Python y R no se declara, cada valor trae   su tipo
- ¿Qué pasa si le pasás un argumento? Probá `python hola.py Ana` y `Rscript hola.R Ana`. al pasarle argumento imprime Hola, Ana
- ¿En cuál te sentiste más cómodo y por qué? (No hay respuesta incorrecta, pero sí
  una respuesta honesta.) en c porque ya lo he usado aunque python se le parece y R se le parece al .py
