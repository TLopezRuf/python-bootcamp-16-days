def turno_perfumeria():
    letra = 'P'
    numero = 000
    while True:
        numero = numero + 1
        turno = letra + '-' + str(numero)
        yield turno



def turno_farmacia():
    letra = 'F'
    numero = 000
    while True:
        numero = numero + 1
        turno = letra + '-' + str(numero)
        yield turno



def turno_cosmetologia():
    letra = 'C'
    numero = 000
    while True:
        numero = numero + 1
        turno = letra + '-' + str(numero)
        yield turno


def decorador(funcion):
    def envoltura(*args, **kwargs):
        print('Tu turno es ')
        turno = funcion(*args, **kwargs)
        print(f'''{turno}. 
Hasta pronto!''')
        return turno
    return envoltura

@decorador
def anunciar_turno(gen):
    return next(gen)