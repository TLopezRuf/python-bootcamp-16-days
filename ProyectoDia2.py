nombre = input('¿Cuál es tu nombre? ')
total_mes = float(input('¿Cuánto vendiste este mes?'))

comision = round((total_mes * 13) / 100, 2)

print(f'Hola {nombre}, este mes vendiste un total de ${total_mes}, por lo que te corresponde ${comision} de comisión.')