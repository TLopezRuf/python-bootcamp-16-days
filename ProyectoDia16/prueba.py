from dotenv import load_dotenv
import os

load_dotenv()
clave = os.getenv('API_KEY')

if clave:
    print('clave encontrada')
else:
    print('no encontrada')