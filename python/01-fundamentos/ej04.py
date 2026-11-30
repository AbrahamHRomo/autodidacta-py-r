"""Ejercicio 4 — Texto y archivos + frecuencias de palabras.

Predicción escrita ANTES de ejecutar (con ejemplo.txt):
    lineas=3 palabras=11 caracteres=56
    perro 4
    sol 3
    gato 2
    casa 1
    luna 1

Versión propia a partir del enunciado del README y de la pista de la clase.
"""

import sys
from pathlib import Path


def main() -> None:
    # sys.argv es la lista de argumentos: [0] es el script, [1] el archivo.
    if len(sys.argv) != 2:
        print("Uso: uv run python python/01-fundamentos/ej04.py <archivo>")
        return

    ruta = Path(sys.argv[1])          # Path = una ruta, no todavía el contenido
    texto = ruta.read_text(encoding="utf-8")  # lee el archivo entero como str

    # splitlines() separa por saltos de línea; split() separa por espacios.
    lineas = texto.splitlines()
    palabras = texto.split()

    # Diccionario = tabla hash: palabra (clave) -> cantidad (valor).
    conteo = {}
    for palabra in palabras:
        # get(clave, 0): si la clave no existe, devuelve 0 en vez de KeyError.
        conteo[palabra] = conteo.get(palabra, 0) + 1

    print(f"lineas={len(lineas)} palabras={len(palabras)} caracteres={len(texto)}")

    # items() da pares (palabra, cantidad). lambda x: x[1] ordena por la cantidad.
    # reverse=True -> de mayor a menor; [:10] -> solo los primeros diez.
    top = sorted(conteo.items(), key=lambda x: x[1], reverse=True)[:10]
    for palabra, cantidad in top:
        print(f"{palabra} {cantidad}")


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# Equivalente en C
#
#     FILE *f = fopen("ejemplo.txt", "r");   // Path.read_text()
#     char linea[256];
#     while (fgets(linea, sizeof linea, f))  // splitlines()
#         ...                                 // contar líneas
#     char *tok = strtok(linea, " \t\n");    // split()
#     while (tok) { ...; tok = strtok(NULL, " \t\n"); }
#     fclose(f);                              // en Python no hay que cerrar
#
# Equivalencias:
#   - fopen/fgets + strtok  ≈  Path.read_text() + splitlines()/split().
#   - tabla hash manual (clave, valor) ≈ diccionario + get(clave, 0).
#   - qsort con comparador ≈ sorted(..., key=lambda x: x[1], reverse=True).
#
# Lo que NO es equivalente:
#   - fgets lee por buffers y hay que reservar char[]; read_text() trae un str
#     entero y Python administra la memoria.
#   - strtok MODIFICA la cadena (mete '\0'); split() devuelve una lista nueva.
#   - len(texto) cuenta caracteres (unicode), no bytes: con acentos puede
#     diferir de wc -c.
