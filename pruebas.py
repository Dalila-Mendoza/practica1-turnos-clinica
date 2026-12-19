"""Pruebas del menú con entradas simuladas. Ejecutar con python pruebas.py."""
import subprocess
import sys
from pathlib import Path

programa = Path(__file__).with_name("clinica.py")
ana = "1|1|2|0123456789|Ana Mora|28|1|25,50|s|"
leo = "1|3|3|0000000002|Leo Paz|8|2|30|N|"


def probar(nombre, entradas, *esperados):
    proceso = subprocess.run([sys.executable, "-X", "utf8", str(programa)],
                             input=(entradas + "5|").replace("|", "\n"),
                             capture_output=True, encoding="utf8", timeout=10, check=True)
    for texto in [*esperados, "Sesión finalizada"]:
        if texto not in proceso.stdout:
            raise AssertionError(nombre + ": falta " + texto + "\n" + proceso.stdout)
    print("OK -", nombre)


probar("Inicio vacío", "2|4|", "No hay turnos", "Libres: 25 | Ocupados: 0")
probar("Menú", "hola|6|", "número entero", "entre 1 y 5")
probar("Registro y listado", ana + leo + "2|", "0123456789 | Ana Mora", "Leo Paz",
       "$25.50 | Prioridad: Sí", "$30.00 | Prioridad: No")
probar("Búsqueda múltiple", ana + ana.replace("1|1|2|", "1|5|5|") + "3|0123456789|",
       "Turnos encontrados: 2", "Viernes 12:00")
probar("Sin coincidencias", ana + "3|0000000000|", "Turnos encontrados: 0")
probar("Conflicto", ana + "1|1|2|4|", "Horario ocupado", "Libres: 24 | Ocupados: 1")
probar("Matriz", ana + leo + "4|", "Lunes       L      O      L      L      L      4",
       "Miércoles   L      L      O      L      L      4", "Libres: 23 | Ocupados: 2")
probar("Datos personales", "1|1|2|123|0123456789|A2|Ana Mora|veinte|-1|28|1|25|S|",
       "exactamente 10", "solo letras", "número entero", "entre 0 y 120", "Turno registrado")
probar("Tarifa y prioridad", ana.replace("25,50|s", "nan|0|1.234|20.75|X|n") + "2|",
       "Valor inválido", "Escriba S o N", "$20.75 | Prioridad: No")
probar("Índices y límites", "1|0|5|6|5|0000000001|Eva Sol|0|4|3|0,01|S|2|",
       "entre 1 y 5", "entre 1 y 3", "Viernes 12:00", "0 años", "$0.01")
llena = ""
for dia in range(1, 6):
    for hora in range(1, 6):
        llena += f"1|{dia}|{hora}|00000000{dia}{hora}|Luz Paz|30|1|10|N|"
probar("Capacidad máxima", llena + "1|4|", "Agenda llena", "Libres: 0 | Ocupados: 25")
