def invertir_lista(lista):
    """Invierte una lista usando una pila."""
    pila = []
    for item in lista:
        pila.append(item)
    invertida = []
    while pila:
        invertida.append(pila.pop())
    return invertida