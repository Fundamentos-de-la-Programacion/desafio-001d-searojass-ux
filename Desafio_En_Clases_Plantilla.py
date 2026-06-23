# ============================================================
# DESAFIO EN CLASES - Juego de Trivia por rondas con ranking
# FPY1101 - Fundamentos de Programacion
# SOLUCIÓN COMPLETA - ALUMNO 1ER AÑO
# ============================================================

# INVESTIGA (1): el modulo random para elegir preguntas al azar.
import random

# Banco de preguntas precargado: LISTA DE DICCIONARIOS
banco_preguntas = [
    {"pregunta": "Cual es la capital de Chile?", "respuesta": "Santiago"},
    {"pregunta": "Cuanto es 7 por 8?", "respuesta": "56"},
    {"pregunta": "Que palabra clave define una funcion en Python?", "respuesta": "def"},
    {"pregunta": "Cual es el simbolo del resto (modulo) en Python?", "respuesta": "%"},
    {"pregunta": "Que tipo de dato es 3.14?", "respuesta": "float"},
    {"pregunta": "Cuantos colores tiene el arcoiris?", "respuesta": "7"},
    {"pregunta": "Que funcion muestra texto en pantalla en Python?", "respuesta": "print"},
    {"pregunta": "Cual es el oceano que limita con Chile?", "respuesta": "Pacifico"},
]


def mostrar_pregunta(pregunta):
    # Recibe un diccionario con clave 'pregunta' y la muestra al usuario.
    print(pregunta["pregunta"])


def normalizar(texto):
    # Debe retornar el texto en minusculas y sin espacios al inicio/fin.
    texto_limpio = texto.lower().strip()
    return texto_limpio


def es_correcta(respuesta_usuario, respuesta_correcta):
    # Debe retornar True si las dos respuestas son iguales tras normalizar.
    return normalizar(respuesta_usuario) == normalizar(respuesta_correcta)


def jugar_ronda(jugador, banco, n):
    # Debe elegir n preguntas al azar del banco, jugarlas y retornar el puntaje.
    print(f"\n--- Turno de {jugador} ---")
    puntaje = 0
    
    # Elegimos n preguntas sin repetir usando random.sample
    preguntas_elegidas = random.sample(banco, n)
    
    for pregunta in preguntas_elegidas:
        mostrar_pregunta(pregunta)
        respuesta_usuario = input("Tu respuesta: ")
        
        if es_correcta(respuesta_usuario, pregunta["respuesta"]):
            print("¡Correcto!")
            puntaje += 1
        else:
            print(f"Incorrecto. La respuesta era: {pregunta['respuesta']}")
        print("-" * 30)
            
    return puntaje


def mostrar_ranking(jugadores):
    # Debe mostrar a los jugadores ordenados por puntaje de mayor a menor,
    # con su posicion, nombre, puntaje y porcentaje de aciertos.
    print("\n=== RANKING FINAL ===")
    
    # Ordenamos de mayor a menor según la clave 'puntaje' usando lambda y reverse=True
    jugadores_ordenados = sorted(jugadores, key=lambda j: j["puntaje"], reverse=True)
    
    posicion = 1
    for jugador in jugadores_ordenados:
        # Controlamos la división por cero si es que no jugaron preguntas
        if jugador["preguntas"] > 0:
            porcentaje = (jugador["puntaje"] / jugador["preguntas"]) * 100
        else:
            porcentaje = 0.0
            
        # Formato exacto exigido: posicion. nombre   puntaje pts   porcentaje% de aciertos
        print(f" {posicion}. {jugador['nombre']}   {jugador['puntaje']} pts   {porcentaje:.2f}% de aciertos")
        posicion += 1


def main():
    print("=== JUEGO DE TRIVIA POR RONDAS ===")
    preguntas_por_ronda = 5

    # Lectura protegida con try/except
    try:
        cantidad_jugadores = int(input("Cuantos jugadores van a jugar? "))
    except ValueError:
        print("Entrada invalida. Se asume 1 jugador.")
        cantidad_jugadores = 1

    jugadores = []
    numero = 1
    while numero <= cantidad_jugadores:
        nombre = input(f"\nNombre del jugador {numero}: ")
        
        # Se llama a jugar_ronda y guardamos los puntos obtenidos
        puntos_obtenidos = jugar_ronda(nombre, banco_preguntas, preguntas_por_ronda)
        
        # Creamos el diccionario del jugador actual
        jugador_dict = {
            "nombre": nombre,
            "puntaje": puntos_obtenidos,
            "preguntas": preguntas_por_ronda
        }
        
        # Agregamos al jugador a la lista general
        jugadores.append(jugador_dict)
        numero = numero + 1

    mostrar_ranking(jugadores)
    print("\nGracias por jugar!")


main()