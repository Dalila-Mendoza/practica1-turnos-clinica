# Turnos de pacientes de una clínica

Práctica 01 · Estructura de Datos · Universidad Estatal Amazónica

## Autores

- Nahomi Thais Jiménez Araujo
- Dalila Yamilet Mendoza Bravo
- Carlos Alberto Plúas Briones

## Ejecución

1. Instale Python 3 (probado con 3.12.16). Solo se usa la biblioteca estándar.
2. Descargue y descomprima el repositorio. Abra una terminal en la carpeta que contiene `clinica.py`.
3. En Windows ejecute `py clinica.py`. En Linux o macOS ejecute `python3 clinica.py`. Si su intérprete se llama `python`, utilice `python clinica.py`.
4. Escriba un número del menú y pulse Enter después de cada respuesta.

## Ejemplo reproducible

- `1` registra. Elija `1` (lunes), `2` (09:00), `0123456789`, `Ana Mora`, `veinte` (se rechaza), `28`, `1` (medicina general), `25,50` y `S`.
- `1` registra otro turno. Elija `3`, `3`, `0000000002`, `Leo Paz`, `8`, `2`, `30` y `N`.
- `2` muestra los dos turnos. Con `3` escriba `0123456789` para encontrar solo el de Ana.
- Intente `1`, `1`, `2`. El horario ocupado se rechaza antes de pedir la cédula.
- `4` debe indicar 23 libres y 2 ocupados. La letra `O` identifica ocupación y `L` indica disponibilidad.
- `5` termina y borra los registros de la sesión.

## Alcance

Solo datos ficticios. Un consultorio compartido, una semana y 25 cupos. La prioridad es informativa. El formato de la cédula se comprueba por longitud y dígitos, sin verificar identidad. La tarifa acepta coma o punto, de 0,01 a 9999,99 USD. No hay almacenamiento permanente.

`Turno` agrupa los ocho campos. `Agenda` controla el vector de 25 registros y la matriz de 5 × 5. Las listas tienen longitud fija durante la ejecución. La consulta recorre las posiciones ocupadas y devuelve todas las coincidencias.

## Pruebas

Ejecute `py pruebas.py` en Windows o `python3 pruebas.py` en Linux o macOS. Deben aparecer 11 líneas `OK`. Cada caso inicia el programa desde cero. Las pruebas son independientes del registro interactivo.

## Créditos

Proyecto académico basado en la guía de práctica 01 y los materiales de la Unidad I de la UEA (2026). Se utilizó ChatGPT de OpenAI como apoyo para la detección y corrección de errores en el código y en la validación de entradas, así como para la elaboración de las pruebas automatizadas (pruebas.py).

Verificación. Se revisaron los ajustes sugeridos, se ejecutaron las cinco opciones del menú y las 11 pruebas automatizadas, y se contrastaron los horarios de los registros con las celdas ocupadas y el total de cupos libres.