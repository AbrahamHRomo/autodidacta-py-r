"""Ejercicio 3 — Struct → dataclass.

Predicción escrita ANTES de ejecutar:
    2024-02-29 bisiesto=True
    1900-02-29 bisiesto=False
    2000-01-01 bisiesto=True
    1999-07-03 bisiesto=False
    2400-02-29 bisiesto=True
    2401-01-01 bisiesto=False

Versión propia a partir del enunciado del README.
"""

from dataclasses import dataclass


@dataclass
class Fecha:
    dia: int
    mes: int
    anio: int

    def es_bisiesto(self) -> bool:
        # Regla: divisible por 4, salvo siglos (...00) que no sean divisibles por 400.
        if self.anio % 400 == 0:
            return True
        if self.anio % 100 == 0:
            return False
        return self.anio % 4 == 0

    def iso(self) -> str:
        # 04d rellena con ceros hasta 4 cifras; 02d lo mismo con 2 cifras.
        return f"{self.anio:04d}-{self.mes:02d}-{self.dia:02d}"


if __name__ == "__main__":
    for fecha in [Fecha(29, 2, 2024), Fecha(29, 2, 1900),
                  Fecha(1, 1, 2000), Fecha(3, 7, 1999),
                  Fecha(29, 2, 2400), Fecha(1, 1, 2401)]:
        # 1900 no es bisiesto: esa fecha sería inválida, pero acá no validamos.
        print(f"{fecha.iso()} bisiesto={fecha.es_bisiesto()}")


# ---------------------------------------------------------------------------
# Equivalente en C
#
#     #include <stdio.h>
#     #include <stdbool.h>
#
#     typedef struct {
#         int dia, mes, anio;
#     } Fecha;
#
#     bool es_bisiesto(Fecha f) {
#         if (f.anio % 400 == 0) return true;
#         if (f.anio % 100 == 0) return false;
#         return f.anio % 4 == 0;
#     }
#
#     void iso(Fecha f, char *salida, size_t n) {
#         snprintf(salida, n, "%04d-%02d-%02d", f.anio, f.mes, f.dia);
#     }
#
#     int main(void) {
#         Fecha f = {29, 2, 2024};   // inicialización manual, campo por campo
#         char s[16];                // buffer con espacio para la cadena
#         iso(f, s, sizeof s);
#         printf("%s bisiesto=%s\n", s, es_bisiesto(f) ? "True" : "False");
#         return 0;
#     }
#
# Equivalencias:
#   - struct Fecha {...}      ≈  @dataclass class Fecha: con los 3 campos.
#   - Fecha f = {29, 2, 2024} ≈  Fecha(29, 2, 2024).
#   - f.anio                  ≈  self.anio (el objeto lleva sus datos adentro).
#
# Líneas y memoria:
#   - Python: 1 decorador + 3 campos + 2 métodos cortos. No hay malloc ni free.
#   - C: typedef, 2 funciones, inicializar y reservar un char[] para el ISO.
#   - El struct en C son 3 int (≈ 12 bytes si int ocupa 4), sin memoria dinámica.
#   - El objeto Python ocupa más: lleva tipo, contador de referencias y un
#     diccionario de atributos. CPython lo libera solo; con __slots__ se reduce.
#
# Lo que NO es equivalente:
#   - En C hay que pasar la estructura a cada función; en Python los métodos
#     reciben self automáticamente.
#   - snprintf escribe en un buffer que vos reservás; iso() devuelve un str nuevo
#     y Python administra esa memoria.
#   - En C no existe imprimir un bool como "True": hay que elegir la cadena.
