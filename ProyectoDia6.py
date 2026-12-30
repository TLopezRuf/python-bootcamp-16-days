from pathlib import Path
import shutil
import os

def limpieza_consola():
   os.system('cls' if os.name == 'nt' else 'clear')


def elegir_categoria(base: Path):
   categorias = []
   for carpeta in base.iterdir():
      if carpeta.is_dir():
         categorias.append(carpeta.name)
   print('Las categorias a elegir son: ')
   for c in categorias:
     print(c)
   while True:
      eleccion = input('Elige una: ').strip().capitalize()
      if eleccion in categorias:
        break
      else:
         print('Ingresa un recetario válido')
   ruta_recetas = base / eleccion
   recetas = list(ruta_recetas.glob('*.txt'))
   return recetas, eleccion


def crear_categoria(base):
   while True:
      new_categoria = input('Ingresa el nombre de la nueva categoria: ').strip().capitalize()
      if new_categoria:
         break
      else:
         print('Ingresa un nombre de categoría válido.')
   new_route = base / new_categoria
   if new_route.exists():
      print(f"La categoría {new_categoria} ya existe.")
   else:
      new_route.mkdir(parents=True, exist_ok=True)
      print(f"La categoría {new_categoria} fue creada con éxito.")


def eliminar_categoria(base: Path):
   _, eleccion = elegir_categoria(base)
   carpeta = base / eleccion
   if any(carpeta.iterdir()):
      char = input(f'La carpeta {eleccion} no está vacía. Si aún así quieres eliminarla por completo ingresa 1, en caso contrario, ingresa cualquier otro carácter')
      if char == '1':
         shutil.rmtree(carpeta)
         print(f'La carpeta {eleccion} fue eliminada con éxito.')
         return
      else:
         print(f'La carpeta {eleccion} no fue eliminada.')
   else:
      carpeta.rmdir()
      print(f'La carpeta {eleccion} fue eliminada con éxito.')

 


def crear_receta(base: Path):
   _, eleccion = elegir_categoria(base)
   titulo = input('Ingresa el nombre de la receta: ').strip().capitalize()
   contenido = input('Ingresa la receta: ').strip()
   new_archivo = base / eleccion / f'{titulo}.txt'
   new_archivo.write_text(contenido, encoding='utf-8')


def eliminar_receta(base: Path):
   recetas, _ = elegir_categoria(base)
   if not recetas:
      print('No hay recetas en esta categoría')
      return
   for i, r in enumerate(recetas, start=1):
      print(f"{i}. {r.stem}")
   while True:
      try:
         num = int(input("Elegí el número de la receta a eliminar: ").strip())
      except ValueError:
         print("Ingresá un número válido.")
         continue
      if 1 <= num <= len(recetas):
         archivo = recetas[num - 1]
         break
      print(f"El número tiene que estar entre 1 y {len(recetas)}.")
   validacion = input(f'¿Seguro que quieres eliminar la receta {archivo.stem}? Si es así ingresa 1, en caso de no querer eliminar ingresa cualquier otro carácter.')
   if validacion == '1':
      archivo.unlink()
      print(f'La receta {archivo.stem} fue eliminada con éxito.')
   else:
      print('No se ha eliminado la receta.')


def leer_receta(base: Path):
  recetas, _ = elegir_categoria(base)
  for i, r in enumerate(recetas, start=1):
     print(f"{i}. {r.stem}")
  while True:
     try:
        num = int(input("Elegí el número de la receta a leer: ").strip())
     except ValueError:
        print("Ingresá un número válido.")
        continue
     if 1 <= num <= len(recetas):
        archivo = recetas[num - 1]
        break
     print(f"El número tiene que estar entre 1 y {len(recetas)}.")
  print(archivo.read_text(encoding="utf-8"))


def elegir_opcion():
   print('''Opciones a elegir:
   Opción 1: Leer receta.
   Opción 2: Crear nueva receta.
   Opción 3: Crear categoría.
   Opción 4: Eliminar receta.
   Opción 5: Eliminar categoría
   Opción 6: Finalizar''') 
   while True:
      try:
         opcion = int(input("Elegí el número de la opción que quieras realizar: ").strip())
      except ValueError:
         print("Tenés que ingresar un número válido (del 1 al 6).")
         continue
      if 1 <= opcion <= 6:
         return opcion
      print("La opción tiene que estar entre 1 y 6.")


def contar_recetas(ruta_base: Path):
  total = 0
  for carpeta in ruta_base.iterdir():
    if carpeta.is_dir():
      total += len(list(carpeta.glob("*.txt")))
  return total


def bienvenida(base):
    usuario = input('Ingresa tu nombre: ').strip()
    cant = contar_recetas(base)
    print(f'¡Bienvenido al administrador de recetas {usuario}! \nLa ruta de acceso a la carpeta de las recetas es: {base}\nLa cantidad de recetas es: {cant}')


def main():
   base = Path('C:/Users/Pcstore/Downloads/Recetas')
   bienvenida(base)
   opcion = elegir_opcion()
   while opcion != 6:
      match opcion:
         case 1:
            limpieza_consola()
            leer_receta(base)
         case 2:
            limpieza_consola()
            crear_receta(base)
         case 3:
            limpieza_consola()
            crear_categoria(base)
         case 4:
            limpieza_consola()
            eliminar_receta(base)
         case 5:
            limpieza_consola()
            eliminar_categoria(base)
      opcion = elegir_opcion() 

main()