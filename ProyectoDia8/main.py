from numeros import turno_cosmetologia, turno_farmacia, turno_perfumeria, anunciar_turno
import os

def limpiar_consola():
    os.system("cls" if os.name == "nt" else "clear")

gen_p = turno_perfumeria()
gen_f = turno_farmacia()
gen_c = turno_cosmetologia()



def elegir_area():
    while True:
        try:
            print('Bienvenido, a continuación elige en que área prefieres un turno.')
            area = (int(input('''Ingresa el número del área que prefieras:
1.    Perfumería.
2.    Farmacia.
3.    Cosméticos.
''')))
        except ValueError:
            print('Error.')
            continue
        if area in (1, 2, 3):
            return area
        print('Ingresa un número válido.')


def main():
    area = elegir_area()
    while area in range(1, 4):
        match area:
            case 1:
                anunciar_turno(gen_p)
            case 2:
                anunciar_turno(gen_f)
            case 3:
                anunciar_turno(gen_c)
        area = elegir_area()


main()