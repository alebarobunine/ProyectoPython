import json
import os
import time



def elegir_tema():
    print("Elige un tema:\n")
    print("1. Python")
    print("2. Peliculas")
    print("3. Videojuegos\n")

    opcion = input("Tema: ")

    if opcion == "1":
        return "preguntas/python.json", "ranking_python.json", "Python"
    elif opcion == "2":
        return "preguntas/peliculas.json", "ranking_peliculas.json", "Peliculas"
    elif opcion == "3":
        return "preguntas/videojuegos.json", "ranking_videojuegos.json", "Videojuegos"
    
def cargar_preguntas(archivo):
    with open(archivo, "r", encoding="utf-8") as f:
        return json.load(f)
    
    

def mostrar_pregunta(p):
    print(p["pregunta"])
    for opcion in p["opciones"]:
        print(opcion)

def obtener_respuesta(tiempo_limite):
    #Inicia el contador para responder la pregunta
    inicio = time.time()
    while True:
        r = input("Tu respuesta: ").upper()
        fin = time.time()

        # Si el tiempo iguala al tiempo_limite que sera 10 en la variable que le damos en la funcion luego, la respuesta falla
        if fin - inicio > tiempo_limite:
            return "TIEMPO_AGOTADO"
        
        if r in ["A", "B", "C", "D"]:
            return r
        
        print("Respuesta inválida.")

def corregir_respuesta(r, correcta):
    return r == correcta

def mostrar_resultados(aciertos, total, tiempo_total):
    porcentaje = (aciertos / total) * 100
    print(f"Aciertos: {aciertos}/{total}")
    print(f"Porcentaje: {porcentaje:.2f}%")
    print(f"Tiempo total: {tiempo_total:.2f} segundos")

    if porcentaje >= 80:
        print("¡Muy bien!\n")
    elif porcentaje >= 50:
        print("Bien, pero puedes mejorar.\n")
    else:
        print("Necesitas practicar.\n")

#Funcion que empieza el cuestionario
def empezar_cuestionario():
    
    aciertos = 0
    archivo_preguntas, archivo_ranking, tema = elegir_tema()
    print("Tienes 10 segundos para responder cada pregunta")
    preguntas = cargar_preguntas(archivo_preguntas)

    # Inicio del tiempo para saber cuanto tarda en contestar todo el cuestionario
    inicio = time.time()
    for pregunta in preguntas:
        mostrar_pregunta(pregunta) 
        print("")
        respuesta = obtener_respuesta(10)
        if respuesta == "TIEMPO_AGOTADO":
            print("⏳ Tiempo agotado. La respuesta se considera incorrecta.")
            resultado = False
        else:
            resultado = corregir_respuesta(respuesta, pregunta["respuesta_correcta"])
        
        if resultado:
            print("✓ ¡Respuesta correcta!\n")
            aciertos+=1
        else:
            print(f"✗ Respuesta incorrecta. La respuesta correcta era {pregunta["respuesta_correcta"]} \n")

    #Finaliza el tiempo de respuesta del cuestionario
    fin = time.time()
    tiempo_total = fin - inicio
    mostrar_resultados(aciertos,len(preguntas), tiempo_total)
    porcentaje = (aciertos / len(preguntas)) * 100
    nombre = input("Introduce tu nombre para guardar tu puntuación: ")
    entrada = {
        "nombre": nombre,
        "aciertos": aciertos,
        "porcentaje": porcentaje,
        "tiempo": tiempo_total
    }
    if os.path.exists(archivo_ranking) and os.path.getsize(archivo_ranking) > 0:
        with open(archivo_ranking, "r") as archivo:
            ranking = json.load(archivo)
    else:
        ranking = []

    ranking.append(entrada)
    ranking.sort(key=lambda x: (-x["aciertos"], x["tiempo"]))


    with open(archivo_ranking, "w") as archivo:
        json.dump(ranking, archivo, indent=4)


    


while True:
    print("""
        --------- MENU ----------
          1. Empezar cuestionario
          2. Ranking
          3. Salir
    """)
    # se añade excepcion para evitar que el programa termine cuando se ingresa un texto o continue al ingresar una opcion que no esta en el menu
    try:
        # pedir opción
        opcion = int(input("Escoge una opcion: "))
        # revisa si la opcion que introduce el usuario esta en el menu
        if opcion not in [1,2,3]:
                # avisar que opcion no se encuentra en el menu
                print("Opción fuera del menú.")
                continue
        
    except ValueError:
        # avisar del error
        print("Opción inválida. Introduce un número.")
        continue
    
    match opcion:
        # primera opcion del menu, ejecuta la funcion del cuestionario que inicia el test y guarda los resultados finales
        case 1:
            empezar_cuestionario()

        # segunda opcion del menu, muestra el ranking por tema guardado en el archivo json, ordenada por aciertos y tiempo
        case 2:
            archivo_preguntas, archivo_ranking, tema = elegir_tema()

            # cargar ranking del tema
            if os.path.exists(archivo_ranking) and os.path.getsize(archivo_ranking) > 0:
                with open(archivo_ranking, "r") as archivo:
                    ranking = json.load(archivo)
            else:
                ranking = []

            # mostrar ranking
            if ranking == []:
                print("Este tema todavía no tiene jugadores en el ranking.")
            else:
                print(f"----- RANKING {tema} -----\n")
                for entrada in ranking:
                    print(f"{entrada['nombre']} - {entrada['aciertos']} aciertos - {entrada['porcentaje']:.2f}% - {entrada['tiempo']:.2f} segundos")
                        


        # tercera opcion del menu, se cierra el programa
        case 3:
            print("Adios")
            break