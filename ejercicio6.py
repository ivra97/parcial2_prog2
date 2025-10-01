def balanceados(expresion):
    """Verifica si (), [], {} están balanceados en una expresión."""
    pila = []
    pares = {'(': ')', '[': ']', '{': '}'}
    for caracter in expresion:
        if caracter in pares:
            pila.append(caracter)
        elif caracter in pares.values():
            if not pila or pares[pila.pop()] != caracter:
                return False
    return not pila

# Ejemplo de uso:
# print(balanceados("{[()]}"))  # True
# print(balanceados("{[(])}"))  # False