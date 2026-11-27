"""Ejercicio 2 — Tipos y conversión.

Predicción escrita ANTES de ejecutar (entradas 8 y 2):
    Primer número: Segundo número: Suma: 10
    Resta: 6
    División: 4.0
    División entera: 4

    Con "hola" en la primera entrada:
    Primer número: Error: escribiste texto donde se esperaba un número entero.

    Con divisor 0 (entradas 8 y 0):
    Primer número: Segundo número: Suma: 8
    Resta: 8
    Error: no se puede dividir por cero.

Versión propia a partir del enunciado del README, sin mirar referencias.
"""

try:
    a = int(input("Primer número: "))
    b = int(input("Segundo número: "))

    print("Suma:", a + b)
    print("Resta:", a - b)
    print("División:", a / b)           # / da resultado con decimales
    print("División entera:", a // b)   # // descarta los decimales

except ValueError:
    # int("hola") no sabe convertir ese texto en entero.
    print("Error: escribiste texto donde se esperaba un número entero.")

except ZeroDivisionError:
    # a / b y a // b con b == 0 no están definidos.
    print("Error: no se puede dividir por cero.")


# ---------------------------------------------------------------------------
# Equivalente en C (strtol / errno)
#
# En C, input() sería fgets sobre un char[]: la entrada llega como texto y
# hay que convertirla a mano. El chequeo que en Python hace int() implícitamente:
#
#     #include <stdio.h>
#     #include <stdlib.h>
#     #include <errno.h>
#     #include <limits.h>
#
#     char entrada[64];
#     char *fin;
#     long valor;
#
#     fgets(entrada, sizeof entrada, stdin);
#     errno = 0;                       // limpio el estado antes de convertir
#     valor = strtol(entrada, &fin, 10);  // 10 = base decimal
#     if (fin == entrada || (*fin != '\n' && *fin != '\0'))
#         ...                          // ValueError: quedó texto sin consumir
#     if (errno == ERANGE || valor < INT_MIN || valor > INT_MAX)
#         ...                          // el número no cabe en int
#
#     if (b == 0) { ... }              // ZeroDivisionError: check manual
#     else { ... }                     // recién acá divido
#
# Equivalencias:
#   - int(x)             ≈ strtol(...) + revisar *fin y errno.
#   - ValueError         ≈ "strtol no consumió todo" o "errno == ERANGE".
#   - ZeroDivisionError  ≈ if (b == 0) antes de dividir; C no lanza excepción.
#
# Lo que NO es equivalente:
#   - atoi("hola") devuelve 0 sin avisar: no sirve para detectar el error.
#   - Dividir int por 0 en C es comportamiento indefinido (normalmente SIGFPE):
#     no hay un `except` que lo atrape, hay que evitarlo.
#   - strtol da long/int; para decimales haría falta strtod(), equivalente a
#     float() en Python.
