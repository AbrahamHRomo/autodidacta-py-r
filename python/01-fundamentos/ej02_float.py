"""Ejercicio 2 (variante) — Tipos y conversión con float.

Copia de ej02.py con los dos int() cambiados por float().
Predicción escrita ANTES de ejecutar:

    Entradas 8 y 2:
        Primer número: Segundo número: Suma: 10.0
        Resta: 6.0
        División: 4.0
        División entera: 4.0

    Entradas 8.5 y 2:
        Primer número: Segundo número: Suma: 10.5
        Resta: 6.5
        División: 4.25
        División entera: 4.0

    Entradas 8 y 0:
        Primer número: Segundo número: Suma: 8.0
        Resta: 8.0
        Error: no se puede dividir por cero.
"""

try:
    # float() acepta decimales: "8.5" funciona, "8" también.
    # Ojo: "8" NO se convierte en 8 (int), sino en 8.0 (float).
    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))

    print("Suma:", a + b)           # 8 + 2 da 10.0, con punto decimal
    print("Resta:", a - b)          # 8.5 - 2 da 6.5
    print("División:", a / b)       # / da float; con 8.5/2 da 4.25

    # // con float descarta los decimales PERO devuelve float:
    # 8.0 // 2.0 -> 4.0 (no 4), 8.5 // 2.0 -> 4.0
    print("División entera:", a // b)

except ValueError:
    # float("hola") falla igual que int("hola"): el texto no es un número.
    print("Error: escribiste texto donde se esperaba un número entero.")

except ZeroDivisionError:
    # 8.0 / 0.0 también lanza ZeroDivisionError; no da infinito en Python.
    # Por eso las dos divisiones no se imprimen y solo se ven suma y resta.
    print("Error: no se puede dividir por cero.")


# ---------------------------------------------------------------------------
# Equivalente en C (strtod / errno)
#
# Acá la conversión ya no es strtol() (que da long) sino strtod():
#
#     #include <stdlib.h>
#     #include <errno.h>
#
#     char entrada[64];
#     char *fin;
#     double valor;
#
#     fgets(entrada, sizeof entrada, stdin);
#     errno = 0;
#     valor = strtod(entrada, &fin);  // acepta "8", "8.5" y hasta "1e3"
#     if (fin == entrada) ...         // ValueError: no leyó ningún número
#     if (errno == ERANGE) ...        // desborde o bajo flotante
#
# Equivalencias:
#   - float(x)  ≈ strtod(...) + revisar fin y errno.
#   - En C, double es el tipo que almacena decimales; en Python, float.
#
# Lo que NO cambia respecto de ej02.py:
#   - ValueError sigue siendo el error de texto no numérico.
#   - ZeroDivisionError sigue saltando antes de imprimir las divisiones.
# Lo que SÍ cambia:
#   - // ahora devuelve 4.0 (float) en vez de 4 (int).
#   - Los resultados se imprimen con punto decimal aunque la entrada sea "8".
