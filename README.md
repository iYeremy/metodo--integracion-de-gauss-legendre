# Gauss-Legendre 

Este programa calcula una integral. Tú escribes la función, el intervalo y cuántos puntos quieres. El programa muestra el resultado y todos los pasos.

## 1. Instalar

No hay nada que instalar del proyecto. Solo necesitas **Python 3** xddddd.

**En Windows:** descargas Python desde `python.org`, lo instalas y marcas la casilla que dice **Add Python to PATH** (esa es la importante, no te la saltes). Luego abres CMD o PowerShell y escribes:

```powershell
python --version
```

Si con `python` no te sale, prueba `py --version`.

**En Mac o Linux:** abres una terminal y escribes:

```bash
python3 --version
```

En cualquier caso, si sale un número de versión, ya está listo.

## 2. Ejecutar

### Si usas VS Code

1. Abre la carpeta del proyecto con `Archivo > Abrir carpeta`.
2. Si no tienes la extensión de Python, instálala: vas al ícono de bloques de la izquierda, buscas `Python` y le das en `Install`.
3. Ve a `Terminal > Nuevo terminal`.
4. Si te pide elegir intérprete, haz `Ctrl + Shift + P`, escribe `Python: Select Interpreter` y eliges Python 3.
5. Escribe el comando de tu sistema (están abajo) y listo.

También puedes darle al botón ▶ de arriba a la derecha; corre el archivo en la misma terminal y te deja responder las preguntas.

### El comando según tu sistema

- **Windows:** `python main.py` (si no funciona, prueba `py main.py`)
- **Mac o Linux:** `python3 main.py`

El programa te pregunta tres cosas. Por ejemplo:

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

En la misma terminal escribes:

- **Windows:** `python -m unittest` (o `py -m unittest`)
- **Mac o Linux:** `python3 -m unittest`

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
- `docs/`: el apunte, el guion y los diagramas del proyecto.
