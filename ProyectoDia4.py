from random import randint
numero = randint(1, 100)

usuario = input('Ingrese su nombre de usuario: ')
print(f'Hola, {usuario}, he elegido un número entre el 1 y el 100 inclusive. Tenes 8 intentos para adivinarlo, sino, has perdido. ¡Mucha suerte!')

intentos = 8
cant_intentos = 0

while intentos > 0:
    n = int(input('Elige un número: '))
    if n == numero:
        cant_intentos = cant_intentos + 1
        print(f'Has ganado. Felicitaciones!! Te ha tomado {cant_intentos} intentos')
        break
    elif n > numero and n < 101:
        intentos = intentos - 1
        cant_intentos = cant_intentos + 1
        print(f'El número ingresado es mayor al número ganador, sigue intentando. Te quedan {intentos} intentos.')
        continue
    elif n < numero and n > 0:
        intentos = intentos - 1
        cant_intentos = cant_intentos + 1
        print(f'El número ingresado es menor al número ganador, sigue intentando. Te quedan {intentos} intentos.')
        continue
    else:
        print(f'El número ingresado no está dentro del rango númerico a adivinar. Intenta de nuevo. Intentos restantes {intentos}')

if intentos == 0:
    print(f'Has perdido, el número a adivinar era {numero}')

         
    
    
