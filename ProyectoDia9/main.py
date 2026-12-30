from datetime import datetime
import re
import math
import os
import time


def analizar_archivo(ruta_archivo, patron, dic, archivo):
    with open(ruta_archivo, 'r') as contenido:
        texto = contenido.read()
        resultado = re.search(patron, texto)
        if resultado:
            nro_serie = resultado.group()
            dic[archivo] = nro_serie
    return dic



def recorrer_ruta(ruta):
    dic = {}
    for carpeta, subcarpeta, archivos in os.walk(ruta):
        for archivo in archivos:
            patron = r'N[A-Za-z]{3}-\d{5}'
            ruta_archivo = os.path.join(carpeta, archivo)
            dic = analizar_archivo(ruta_archivo, patron, dic, archivo)
    return dic

                    
def imprimir(dic, duracion, fecha):
    print(f'''{'-' * 52}
Fecha de búsqueda:\t {fecha}

ARCHIVO \t NRO. SERIE
{'-' * 7} \t {'-'*10}''')
    for key, value in dic.items():
        print(f'{key} \t {value}')
    print(f'''
Números encontrados: {len(dic)}
Duración de la búsqueda: {duracion} segundo/s
{'-' * 52}''')
    


        

def main():
    inicio = time.time()
    ruta = "C:/Dev/CursoPython/ProyectoDia9/Mi_Gran_Directorio"
    diccionario= recorrer_ruta(ruta)
    fecha = datetime.now().strftime("%d/%m/%Y")
    final = time.time()
    duracion = math.ceil(final - inicio)
    imprimir(diccionario, duracion, fecha)
    




main()
