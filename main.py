import os # modulo que permite interactuar con el sistema operativo(abrir archivos, directorios, etc)
import sys # modulo o libreria que permite interactuar con el sistema de python 

# Agregamos el directorio padre al path de python
PROJECT_ROOT = os.path.abspath( # Convierte una ruta relativa en una ruta absoluta completa
    os.path.join( #Une rutas en forma compatible con el sistema operativo
        os.path.dirname(__file__), #Devuelve la ruta de la carpeta que contiene el archivo actual
        os.pardir #Es una constante que representa el nombre del directorio padre
    )
)

sys.path.append(PROJECT_ROOT) # Añade la carpeta raíz del proyecto a los lugares donde Python busca módulos.

# os.path.dirname(__file__) devuelve el directorio 1
# del archivo actual
# os.pardir devuelve el nombre del directorio padre
# os.path.join une los dos directorios
# os.path.abspath devuelve la ruta absoluta del directorio
# sys.path.append agrega el directorio al path de python

from View.MainMenu import MainMenu # importa la clase del menu principal 

if __name__ == "__main__":
    main_menu = MainMenu()
    main_menu.menu()
