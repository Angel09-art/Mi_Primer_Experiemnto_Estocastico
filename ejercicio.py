import random

def crear_baraja_uno():
    colores = ["Rojo", "Verde", "Azul", "Amarillo"]
    numeros = [str(i) for i in range(10)]
    especiales = ["+2", "Reverse", "Skip"]
    comodines = ["Wild", "+4"]

    baraja = []

    for color in colores:
        for num in numeros:
            baraja.append(f"{color} {num}")
        for esp in especiales:
            baraja.append(f"{color} {esp}")

    for _ in range(4):
        for c in comodines:
            baraja.append(c)

    return baraja

def cartas_hasta_objetivo(baraja, objetivo):
    random.shuffle(baraja)
    contador = 0
    for carta in baraja:
        contador += 1
        if carta.lower() == objetivo.lower():
            return contador
    return None  

if __name__ == "__main__":
    baraja = crear_baraja_uno()
    print("Baraja UNO creada con", len(baraja), "cartas.")

    while True:
        objetivo = input("Ingresa la carta que deseas encontrar (ejemplo: 'Rojo 2', '+4', 'Wild'): ")
        intentos = cartas_hasta_objetivo(baraja.copy(), objetivo)
        if intentos:
            print(f"Se necesitaron {intentos} cartas para encontrar {objetivo}.")
        else:
            print("La carta no se encontró en la baraja.")

        continuar = input("¿Quieres intentarlo de nuevo con otra carta? (s/n): ").strip().lower()
        if continuar != 's':
            print("Gracias por participar en la simulación.")
            break
