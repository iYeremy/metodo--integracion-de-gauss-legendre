# Gauss-Legendre fácil

Este programa calcula una integral. Tú escribes la función, el intervalo y cuántos puntos quieres. El programa muestra el resultado y todos los pasos.

## 1. Instalar

No hay nada que instalar. Solo necesitas **Python 3**.

Si quieres revisar si ya lo tienes, abre una terminal y escribe:

```bash
python3 --version
```

Si sale un número de versión, ya está listo.

## 2. Ejecutar

Entra a la carpeta del proyecto y escribe:

```bash
python3 main.py
```

El programa te preguntará tres cosas. Por ejemplo:

```text
Funcion f(x): x**2
Limite inferior: 2
Limite superior: 5
Cantidad de puntos: 2
```

Y muestra una tabla con los cálculos y al final:

```text
Resultado aproximado: 39.000000000000
```

## 3. Qué funciones puedes escribir

Puedes usar `x`, los números, `+`, `-`, `*`, `/`, `**` y paréntesis.

También puedes usar:

`sin(x)`, `cos(x)`, `tan(x)`, `exp(x)`, `log(x)`, `log10(x)`, `sqrt(x)`, `fabs(x)`, `pi` y `e`.

Ejemplos: `x**2`, `sin(x)`, `exp(-x**2)`, `sqrt(x+1)`.

No se permiten otras palabras ni otras funciones. Es por seguridad.

## 4. Probar el programa

Para correr las pruebas, escribe:

```bash
python3 -m unittest
```

Si sale `OK`, todo está bien.

## 5. Cosas que hay que saber

- El resultado es una **aproximación**, no siempre un número exacto.
- Con polinomios pequeños el resultado suele ser exacto.
- La función debe poder calcularse en todos los puntos del intervalo.
- El número de puntos va de 1 a 50.
- El programa no divide el intervalo en partes; usa una sola regla.

## 6. Archivos

- `main.py`: habla con la persona y lee la función.
- `gauss_legendre.py`: hace los cálculos.
- `test_gauss_legendre.py`: comprueba que los cálculos estén bien.
- `modelo.py`: un ejemplo antiguo con tabla; el programa no lo usa.

## 7. Licencia

MIT. Puedes leer los detalles en el archivo `LICENSE`.
