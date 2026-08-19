preguntas = [
    {
        "pregunta": "¿Qué función se utiliza para mostrar algo por pantalla en Python?",
        "opciones": ["A. show()", "B. print()", "C. display()", "D. write()"],
        "respuesta_correcta": "B. print()"
    },
    {
        "pregunta": "¿Cuál de estas opciones crea correctamente una variable?",
        "opciones": ["A. int edad = 20", "B. variable edad = 20", "C. edad = 20", "D. edad := int 20"],
        "respuesta_correcta": "C. edad = 20"
    },
    {
        "pregunta": '¿Qué tipo de dato es "Hola"?',
        "opciones": ["A. int", "B. float", "C. bool", "D. string"],
        "respuesta_correcta": "D. string"
    },
    {
        "pregunta": "¿Qué símbolo se utiliza para hacer una comparación de igualdad?",
        "opciones": ["A. =", "B. ===", "C. !=", "D. =="],
        "respuesta_correcta": "D. =="
    },
    {
        "pregunta": "¿Qué palabra se utiliza para crear una condición en Python?",
        "opciones": ["A. if", "B. when", "C. condition", "D. check"],
        "respuesta_correcta": "A. if"
    },
    {
        "pregunta": "¿Qué resultado produce 10 % 3?",
        "opciones": ["A. 3", "B. 1", "C. 0", "D. 3.33"],
        "respuesta_correcta": "B. 1"
    },
    {
        "pregunta": "¿Cuál de estos valores es de tipo booleano?",
        "opciones": ["A. True", "B. 1", "C. 'false'", "D. boolean"],
        "respuesta_correcta": "A. True"
    },
    {
        "pregunta": "¿Qué hace input()?",
        "opciones": ["A. Muestra un mensaje por pantalla", "B. Permite recibir información del usuario", "C. Crea una variable automáticamente", "D. Cierra el programa"],
        "respuesta_correcta": "B. Permite recibir información del usuario"
    },
    {
        "pregunta": "¿Qué resultado produce este código? x=5 y=3 print(x + y)",
        "opciones": ["A. 2", "B. 8", "C. 15", "D. 53"],
        "respuesta_correcta": "B. 8"
    },
    {
        "pregunta": '¿Qué resultado produce este código? edad = 20 if edad >= 18:print("Mayor de edad") else:print("Menor de edad")',
        "opciones": ["A. 20", "B. Menos de edad", "C. Mayor de edad", "D. No muestra nada"],
        "respuesta_correcta": "B. Mayor de edad"
    }
]
    
def cargar_preguntas():
    pass
def mostrar_pregunta(pregunta):
    pass 
def obtener_respuesta():
    pass
def corregir_respuesta(respuesta, correcta):
    pass
def mostrar_resultados(aciertos, total):
    pass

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
            print()

        case 2:
            print("Este es el ranking actual")

        case 3:
            print("Adios")
            break