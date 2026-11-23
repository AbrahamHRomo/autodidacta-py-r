"""Ejercicio 1 — Referencias y mutabilidad.

Predicción escrita ANTES de ejecutar:
    [1, 2, 3, 4]
    [1, 2, 3, 4] [1, 2, 3, 4, 5]

Versión propia a partir del enunciado del README, sin mirar referencias.py.
"""

a = [1, 2, 3]
b = a            # alias: b y a apuntan a la MISMA lista
b.append(4)      # mutar la lista compartida también cambia lo que ve a
print(a)

c = a[:]         # copia: c es OTRA lista con los mismos elementos
c.append(5)      # Esto solo cambia c; a se queda como estaba
print(a, c)


# ---------------------------------------------------------------------------
# Equivalente en C (y lo que NO lo es)
#
# En C no existe `list` ni `.append()`. La traducción honesta es un array de
# tamaño fijo más un puntero (una flecha que guarda una dirección de memoria):
#
#     #include <stdio.h>
#
#     int main(void) {
#         int a[4] = {1, 2, 3, 0};  // reservo 4 casillas: ya sé que entrará un 4
#         int *b = a;               // ≈ b = a   -> alias, misma dirección
#         b[3] = 4;                 // ≈ b.append(4) -> muta también a
#
#         int c[5];
#         for (int i = 0; i < 4; i++) c[i] = a[i];  // ≈ c = a[:] -> copia manual
#         c[4] = 5;
#
#         for (int i = 0; i < 4; i++) printf("%d ", a[i]);
#         printf("\n");
#         for (int i = 0; i < 5; i++) printf("%d ", c[i]);
#         printf("\n");
#         return 0;
#     }
#
# Equivalencias:
#   - `b = a`        ≈  `int *b = a;`              -> dos nombres, misma caja.
#   - `b.append(4)`  ≈  `b[3] = 4;`                -> el cambio se ve en a.
#   - `c = a[:]`     ≈  `for (...) c[i] = a[i];`   -> otra caja, mismo contenido.
#
# Lo que NO es equivalente:
#   - En C no hay append ni crecimiento automático: si a fuera `int a[3]`,
#     escribir `a[3]` sería fuera de rango (comportamiento indefinido).
#   - Python guarda el largo dentro de la lista (`len(a)`); en C hay que
#     llevar un `int n` separado.
#   - `print(a, c)` no existe: se imprime con `printf` y `%d`, elemento a elemento.
#   - Con `malloc`/`realloc` sí se puede crecer, pero `realloc` puede mudar la
#     memoria y dejar `b` colgando (dangling pointer). En Python el alias sobrevive.
#   - Python libera la memoria solo; en C con malloc hay que llamar a `free`.
