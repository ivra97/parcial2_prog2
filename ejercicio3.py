def contar_pares(lista):
    """Cuenta los elementos pares en una lista. Complejidad O(n)."""
    contador = 0
    for elemento in lista:
        if elemento % 2 == 0:
            contador += 1
    return contador


# Ejemplo de uso
if __name__ == "__main__":
    print("Ejemplos de uso de la función contar_pares(lista):")
    print()
    
    # Ejemplo 1: Lista mixta
    lista1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    resultado1 = contar_pares(lista1)
    print(f"Lista: {lista1}")
    print(f"Números pares: {[x for x in lista1 if x % 2 == 0]}")
    print(f"Cantidad de pares: {resultado1}")
    print()
    
    # Ejemplo 2: Solo números impares
    lista2 = [1, 3, 5, 7, 9]
    resultado2 = contar_pares(lista2)
    print(f"Lista: {lista2}")
    print(f"Cantidad de pares: {resultado2}")
    print()
    
    # Ejemplo 3: Solo números pares
    lista3 = [2, 4, 6, 8, 10]
    resultado3 = contar_pares(lista3)
    print(f"Lista: {lista3}")
    print(f"Cantidad de pares: {resultado3}")
    print()
    
    # Ejemplo 4: Lista vacía
    lista4 = []
    resultado4 = contar_pares(lista4)
    print(f"Lista: {lista4}")
    print(f"Cantidad de pares: {resultado4}")
    print()
    
    # Ejemplo 5: Lista con números negativos
    lista5 = [-4, -3, -2, -1, 0, 1, 2, 3, 4]
    resultado5 = contar_pares(lista5)
    print(f"Lista: {lista5}")
    print(f"Números pares: {[x for x in lista5 if x % 2 == 0]}")
    print(f"Cantidad de pares: {resultado5}")
    print()
    
    # Demostración de complejidad O(n)
    print("Demostración de complejidad O(n):")
    tamaños = [10, 100, 1000]
    for n in tamaños:
        lista_test = list(range(n))  # Lista de 0 a n-1
        pares = contar_pares(lista_test)
        print(f"Lista de tamaño {n}: {pares} números pares (iteraciones: {n})")