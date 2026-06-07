equipos=[]
with open("Input/equiposChampions.csv","r") as archivo:
    encabezado = archivo.readline().strip()
    for linea in archivo:
        datos = linea.strip().split(",")
        diccionarioEquipo = {
            "nombre": datos[0],
            "ganados": int(datos[1]),
            "empatados": int(datos[2]),
            "perdidos": int(datos[3]),
            "golesFavor": int(datos[4]),
            "golesContra": int(datos[5])
        }
        equipos.append(diccionarioEquipo)

def CalcularPuntos(equipo):
    total = equipo["ganados"]*3 + equipo["empatados"]
    return total

for equipo in equipos:
    puntosObtenidos = CalcularPuntos(equipo)
    equipo["puntos"] = puntosObtenidos
    diferenciaGoles = equipo["golesFavor"] - equipo["golesContra"]
    equipo["diferenciaGoles"]=diferenciaGoles

def liderTabla(equipos):
    cantidad = len(equipos)
    for i in range(cantidad):
        for j in range (0 , cantidad - i - 1):
            equipoIzq = equipos[j]
            equipoDer = equipos[j+1]
            if(equipoIzq["puntos"]<equipoDer["puntos"]) or (equipoIzq["puntos"]==equipoDer["puntos"]and equipoIzq["diferenciaGoles"]<equipoDer["diferenciaGoles"]):
                equipos[j], equipos[j+1] = equipos[j+1], equipos[j]
    lider = equipos[0]
    print(f"El líder de la tabla es: {lider['nombre']} con {lider['puntos']} puntos.\n Partidos ganados: {lider['ganados']}\n Partidos perdidos: {lider['perdidos']}\n Partidos empatados: {lider['empatados']}")
liderTabla(equipos)

with open("Output/championsSalida.csv", "w") as archivoSalida:
    titulos = f"posicion, {encabezado}, puntos, diferenciaGoles\n"
    archivoSalida.write(titulos)
    posicion = 1
    for equipo in equipos:
        linea = f"{posicion} - {equipo['nombre']}, {equipo['ganados']}, {equipo['empatados']}, {equipo['perdidos']}, {equipo['golesFavor']}, {equipo['golesContra']}, {equipo['puntos']}, {equipo['diferenciaGoles']}\n"
        archivoSalida.write(linea)
        posicion += 1