def operacion(n):
    suma = 0  
    for i in range(n):  
        for j in range(i, n):  
            suma += i * j  
    return suma  

# Ejemplo de uso
if __name__ == "__main__":
    # Prueba con diferentes valores
    print("Ejemplos de uso de la función operacion(n):")
    print()
    
    # Ejemplo 1: n = 3
    n1 = 3
    resultado1 = operacion(n1)
    print(f"operacion({n1}) = {resultado1}")
    print("Desglose:")
    print("  i=0: j=0,1,2 → 0*0 + 0*1 + 0*2 = 0")
    print("  i=1: j=1,2   → 1*1 + 1*2 = 3") 
    print("  i=2: j=2     → 2*2 = 4")
    print("  Total: 0 + 3 + 4 = 7")
    print()
    
    # Ejemplo 2: n = 4
    n2 = 4
    resultado2 = operacion(n2)
    print(f"operacion({n2}) = {resultado2}")
    print()
    
    # Ejemplo 3: n = 5
    n3 = 5
    resultado3 = operacion(n3)
    print(f"operacion({n3}) = {resultado3}")
    print()
    
    # Mostrar crecimiento cuadrático
    print("Observa el crecimiento cuadrático:")
    for i in range(1, 6):
        resultado = operacion(i)
        iteraciones = i * (i + 1) // 2
        print(f"n={i}: resultado={resultado}, iteraciones={iteraciones}")