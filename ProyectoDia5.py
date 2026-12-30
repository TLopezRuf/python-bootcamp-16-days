from random import choice

def elegir_palabra():
    lista_palabras = ['manzana', 'auto', 'estadio', 'almohada', 'carnaval']
    palabra = choice(lista_palabras)
    guiones = '-' * len(palabra)
    return palabra, guiones

def elegir_letra():
    letra = input('Elige una letra: ')
    return letra

def verificar_letra(palabra, guiones, letra, vidas):
    adivinaste = False
    progreso = list(guiones)
    for i in range(len(palabra)):
        if palabra[i] == letra:
            progreso[i] = letra
            adivinaste = True
    if adivinaste:
        print('Adivinaste!')    
    else:
        vidas = vidas - 1
        print(f'No adivinaste. Te quedan {vidas} vidas')

    return ''.join(progreso), vidas





vidas = 6
palabra, guiones = elegir_palabra()
print(f'Palabra a adivinar: {guiones}')

while vidas > 0 and palabra != guiones:
    letra = elegir_letra()
    guiones, vidas = verificar_letra(palabra, guiones, letra, vidas)
    print(f'Palabra a adivinar: {guiones}')

if guiones == palabra:
    print(f'¡Ganaste! La palabra era {palabra} Felicitaciones')
else:
    print(f'Has perdido. La palabra era: {palabra}')