"""Agenda semanal de un consultorio. Práctica 1 de Estructura de Datos."""

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
HORAS = ["08:00", "09:00", "10:00", "11:00", "12:00"]
ESPECIALIDADES = ["Medicina general", "Pediatría", "Dermatología"]
CAPACIDAD = len(DIAS) * len(HORAS)


class Turno:
    """Registro de los ocho datos de una reserva."""

    def __init__(self, cedula, nombres, edad, especialidad, dia, hora, valor, prioridad):
        self.__cedula = cedula
        self.__nombres = nombres
        self.__edad = edad
        self.__especialidad = especialidad
        self.__dia = dia
        self.__hora = hora
        self.__valor = valor
        self.__prioridad = prioridad

    def coincide(self, cedula):
        return self.__cedula == cedula

    def mostrar(self):
        tipo = "Sí" if self.__prioridad else "No"
        print(f"{self.__cedula} | {self.__nombres} | {self.__edad} años")
        print(f"{self.__especialidad} | {DIAS[self.__dia]} {HORAS[self.__hora]}")
        print(f"Consulta: ${self.__valor:.2f} | Prioridad: {tipo}")


class Agenda:
    """Un vector de registros y una matriz de disponibilidad."""

    def __init__(self):
        self.__turnos = [None] * CAPACIDAD
        self.__cantidad = 0
        # Cada día tiene una fila independiente. True significa libre.
        self.__libre = [[True] * len(HORAS) for dia in DIAS]

    def registrar(self):
        if self.__cantidad == CAPACIDAD:
            print("Agenda llena. No hay cupos disponibles.")
            return

        dia = elegir("Día", DIAS)
        hora = elegir("Hora", HORAS)
        if not self.__libre[dia][hora]:
            print("Horario ocupado. Elija otro turno desde el menú.")
            return

        cedula = leer_cedula()
        nombres = leer_nombres()
        edad = leer_entero("Edad: ", 0, 120)
        especialidad = elegir("Especialidad", ESPECIALIDADES)
        valor = leer_valor()
        respuesta = input("¿Atención prioritaria? (S/N): ").strip().upper()
        while respuesta not in ["S", "N"]:
            respuesta = input("Escriba S o N: ").strip().upper()
        prioridad = respuesta == "S"

        # Actualizar las dos estructuras solo cuando todos los datos sean válidos.
        nuevo = Turno(cedula, nombres, edad, especialidad, dia, hora, valor, prioridad)
        self.__turnos[self.__cantidad] = nuevo
        self.__cantidad += 1
        self.__libre[dia][hora] = False
        print(f"Turno registrado: {nombres} | {DIAS[dia]} {HORAS[hora]}.")

    def visualizar(self):
        if self.__cantidad == 0:
            print("No hay turnos registrados.")
        for i in range(self.__cantidad):
            print(f"--- Turno {i + 1} ---")
            self.__turnos[i].mostrar()

    def consultar(self):
        cedula = leer_cedula()
        encontrados = 0
        for i in range(self.__cantidad):
            turno = self.__turnos[i]
            if turno.coincide(cedula):
                turno.mostrar()
                encontrados += 1
        print(f"Turnos encontrados: {encontrados}")

    def reporte(self):
        print("Disponibilidad semanal | L = libre, O = ocupado")
        print(f"{'Día':12}", end="")
        for hora in HORAS:
            print(f"{hora:7}", end="")
        print("Libres")
        total = 0
        for i in range(len(DIAS)):
            print(f"{DIAS[i]:12}", end="")
            libres = 0
            for j in range(len(HORAS)):
                if self.__libre[i][j]:
                    libres += 1
                    print("L      ", end="")
                else:
                    print("O      ", end="")
            print(libres)
            total += libres
        print(f"Libres: {total} | Ocupados: {self.__cantidad} | Total: {CAPACIDAD}")


def leer_entero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))
            if minimo <= numero <= maximo:
                return numero
            print(f"Ingrese un número entre {minimo} y {maximo}.")
        except ValueError:
            print("Ingrese un número entero.")


def elegir(titulo, opciones):
    for i in range(len(opciones)):
        print(f"{i + 1}. {opciones[i]}", end="  ")
    print()
    # El primer elemento tiene índice cero.
    return leer_entero(titulo + ": ", 1, len(opciones)) - 1


def leer_cedula():
    while True:
        dato = input("Cédula (10 dígitos): ").strip()
        if len(dato) == 10 and dato.isascii() and dato.isdigit():
            return dato
        print("La cédula debe contener exactamente 10 dígitos.")


def leer_nombres():
    while True:
        nombre = " ".join(input("Nombres: ").split())
        if 2 <= len(nombre) <= 80 and nombre.replace(" ", "").isalpha():
            return nombre
        print("Use solo letras y espacios, de 2 a 80 caracteres.")


def leer_valor():
    while True:
        dato = input("Valor de consulta (USD): ").strip().replace(",", ".")
        partes = dato.split(".")
        if (len(partes) <= 2 and dato.isascii() and partes[0].isdigit()
                and (len(partes) == 1 or (partes[1].isdigit() and len(partes[1]) <= 2))):
            valor = float(dato)
            if 0 < valor <= 9999.99:
                return valor
        print("Valor inválido. Use de 0,01 a 9999,99 con hasta dos decimales.")


def main():
    agenda = Agenda()
    while True:
        print("\nTURNOS DE LA CLÍNICA")
        print("1. Registrar   2. Visualizar   3. Consultar por cédula")
        print("4. Disponibilidad semanal      5. Salir")
        opcion = leer_entero("Opción: ", 1, 5)
        if opcion == 1:
            agenda.registrar()
        elif opcion == 2:
            agenda.visualizar()
        elif opcion == 3:
            agenda.consultar()
        elif opcion == 4:
            agenda.reporte()
        else:
            print("Sesión finalizada. Los turnos no se guardan al salir.")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nSesión interrumpida. Se descartaron los datos de la sesión.")
