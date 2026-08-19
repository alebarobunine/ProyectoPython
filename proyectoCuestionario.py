def cargar_preguntas():
    preguntas = [
        {
            "pregunta": "¿Qué función se utiliza para mostrar algo por pantalla en Python?",
            "opciones": ["A. show()", "B. print()", "C. display()", "D. write()"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cuál de estas opciones crea correctamente una variable?",
            "opciones": ["A. int edad = 20", "B. variable edad = 20", "C. edad = 20", "D. edad := int 20"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": '¿Qué tipo de dato es "Hola"?',
            "opciones": ["A. int", "B. float", "C. bool", "D. string"],
            "respuesta_correcta": "D"
        },
        {
            "pregunta": "¿Qué símbolo se utiliza para hacer una comparación de igualdad?",
            "opciones": ["A. =", "B. ===", "C. !=", "D. =="],
            "respuesta_correcta": "D"
        },
        {
            "pregunta": "¿Qué palabra se utiliza para crear una condición en Python?",
            "opciones": ["A. if", "B. when", "C. condition", "D. check"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Qué resultado produce 10 % 3?",
            "opciones": ["A. 3", "B. 1", "C. 0", "D. 3.33"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cuál de estos valores es de tipo booleano?",
            "opciones": ["A. True", "B. 1", "C. 'false'", "D. boolean"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Qué hace input()?",
            "opciones": ["A. Muestra un mensaje por pantalla", "B. Permite recibir información del usuario", "C. Crea una variable automáticamente", "D. Cierra el programa"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué resultado produce este código? x=5 y=3 print(x + y)",
            "opciones": ["A. 2", "B. 8", "C. 15", "D. 53"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": '¿Qué resultado produce este código? edad = 20 if edad >= 18:print("Mayor de edad") else:print("Menor de edad")',
            "opciones": ["A. 20", "B. Menos de edad", "C. Mayor de edad", "D. No muestra nada"],
            "respuesta_correcta": "C"
        }
    ]
    return preguntas
    

def mostrar_pregunta(p):
    print(p["pregunta"])
    for opcion in p["opciones"]:
        print(opcion)

def obtener_respuesta():
    while True:
        r = input("Tu respuesta: ").upper()
        if r in ["A", "B", "C", "D"]:
            return r
        print("Respuesta inválida.")

def corregir_respuesta(r, correcta):
    return r == correcta

def mostrar_resultados(aciertos, total):
    porcentaje = (aciertos / total) * 100
    print(f"Aciertos: {aciertos}/{total}")
    print(f"Porcentaje: {porcentaje:.2f}%")

    if porcentaje >= 80:
        print("¡Muy bien!")
    elif porcentaje >= 50:
        print("Bien, pero puedes mejorar.")
    else:
        print("Necesitas practicar.")

def empezar_cuestionario():
    preguntas = cargar_preguntas()
    aciertos = 0
    for pregunta in preguntas:
        mostrar_pregunta(pregunta) 

        respuesta = obtener_respuesta()

        resultado = corregir_respuesta(respuesta, pregunta["respuesta_correcta"])
        if resultado:
            aciertos+=1
            
    mostrar_resultados(aciertos,len(preguntas))
    


while True:
    print("""
        ----- INVENTARIO DEL MERCADER ------
          1. Empezar cuestionario
          2. Ranking
          3. Salir
    """)
    opcion = int(input("Escoge una opcion: "))
    match opcion:
        case 1:
            empezar_cuestionario()

        case 2:
            print("Este es el ranking actual")

        case 3:
            print("Adios")
            break