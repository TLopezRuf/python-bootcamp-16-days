import os

class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente(Persona):
    def __init__(self, nombre, apellido, nro_cuenta, balance):
        super().__init__(nombre, apellido)
        self.nro_cuenta= nro_cuenta
        self.balance = balance

    def __str__(self):
        return f'{self.nombre} {self.apellido} \nNumero de cuenta: {self.nro_cuenta} \nSaldo actual: ${self.balance}'

    def depositar(self, monto):
        self.balance = self.balance + monto
        print(f'El depósito fue realizado con éxito. Su nuevo saldo es {self.balance}')

    def retirar(self, monto):
        self.balance = self.balance - monto
        print(f'El retiro fue realizado con éxito. Su nuevo saldo es {self.balance}')


def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")



def deposito(cliente):
    monto = float(input('Ingrese el monto a depositar: '))
    if monto > 0:
        cliente.depositar(monto)


def retirar(cliente):
    monto = float(input('Ingrese el monto a retirar: '))
    if monto > 0:
        if monto <= cliente.balance:
            cliente.retirar(monto)
        else:
            print(f'El monto ingresado es mayor al saldo de la cuenta. Saldo actual de la cuenta: {cliente.balance}')
    else:
        print('El monto ingresado no es válido.')


def ingresar_usuario():
    nombre = input('Ingresa tu nombre: ').strip().title()
    apellido = input('Ingresa tu apellido: ').strip().title()
    nro_cuenta = int(input('Ingresa tu número de cuenta: '))
    balance = float(input('Ingresa el balance actual: '))
    return Cliente(nombre, apellido, nro_cuenta, balance)



def mensaje():
    num = int(input('''
Opción 1: Depositar dinero.
Opción 2: Retirar dinero.
Opción 3: Finalizar operación.
            
Ingresa el número de la operación a realizar: '''))
    return num


def main():
    cliente = ingresar_usuario()
    print(f'Bienvenido {cliente.nombre} {cliente.apellido}. Elige una de las siguientes opciones para avanzar')
    num = mensaje()
    limpiar_pantalla()
    while num != 3:
        if num == 1:
            deposito(cliente)
        else:
            retirar(cliente)
        num = mensaje()
        limpiar_pantalla()

main()
        

