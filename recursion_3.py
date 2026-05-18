
def IngresoDatos(valor, lista):
    if not lista:
        return 0

    primero = lista[0]
    resto = lista[1:]

    if primero >= valor:
        return primero + IngresoDatos(valor, resto)
    else:
        return IngresoDatos(valor, resto)

valores = [3, 10, 34, 22, 1, 55]
limite = 30

resultado = IngresoDatos(limite, valores)
print(f"La suma de los valores mayor o igual que {limite} es: {resultado}")

