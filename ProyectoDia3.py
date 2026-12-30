texto = input('Ingresa un texto: ')
letra_1= input('Ingresa la primera letra: ').lower()
letra_2= input('Ingresa la segunda letra: ').lower()
letra_3= input('Ingresa la tercera letra: ').lower()

letras = []
letras.append(letra_1)
letras.append(letra_2)
letras.append(letra_3)


cant_primer_letra = texto.lower().count(letras[0])
cant_segunda_letra = texto.lower().count(letras[1])
cant_tercera_letra = texto.lower().count(letras[2])

print(f'La primer letra ingresada "{letras[0]}", aparece {cant_primer_letra} veces en el texto, la segunda letra ingresada "{letras[1]}", aparece {cant_segunda_letra} veces, y la tercera letra "{letras[2]}" aparece {cant_tercera_letra} veces.')

palabras = texto.split()
cant_palabras = len(palabras)

print(f'La cantidad de palabras del texto ingresado es : {cant_palabras}')

print(f'La primer letra del texto ingresado es : {texto[0]}, mientras que la ultima letra es: {texto[-1]}')

print(f'El texto en reversa es: {texto[::-1]}')

palabras.reverse()
texto_invertido = ' '.join(palabras)

print(f'El texto en reversa es: {texto_invertido}')


respuesta = { True: 'La palabra "python" aparece en el texto.', 
             False: 'La palabra "python" no aparece en el texto.'
             }

esta_python = 'python' in texto.lower()

print(respuesta[esta_python])


