from os import system

from .ContactView import ContactView
from .UserView import UserView


class MainMenu:

    def menu(self):
        while True:
            system("cls")
            print(" Bienvenido a la agenda de contactos ".center(50, "#"))
            print("1. Login de usuario")
            print("2. Registro de usuario")
            print("3. Listar Usuarios")
            print("4. Salir del programa")
            print("5. Baja de usuario")
            print("-" * 50)
            option = input("Ingrese una opcion: ")
            if option == "1":
                user_view = UserView()
                validation = user_view.login_menu()
                if validation[0] == True:
                    user = validation[1]
                    ContactView(user).menu()
                else:
                    print(" Usuario o contraseña incorrecta ".center(50, "!"))
                    input(" Presione enter para continuar ".center(50, "!"))
            elif option == "2":
                user_view = UserView()
                validation = user_view.add_user_menu()
            elif option == "3":
                user_view = UserView()
                validation = user_view.list_users()
            #se agrega la opcion 5 que es el delete
            elif option == "5": #valida que se haya puesto u 5 en la terminal
                user_view = UserView() # se instancia en la clase UserView
                validation = user_view.delete_users() #Se hace en la clase una instancia al metodo delete que es el 
                if validation == False:
                    system("cls")
                    print(" Usuario o contraseña incorrecta ".center(50, "!"))
                    input(" Presione enter para continuar ".center(50, "!"))
                else:
                    system("cls")
                    print(" Usuario eliminado correctamente ".center(50, "#"))
                    input(" Presione enter para continuar ".center(50, "#"))
                pass
            elif option == "4":
                break
            else:
                print(" Opcion incorrecta ".center(50, "!"))
                input(" Presione enter para continuar ".center(50, "!"))


if __name__ == "__main__":
    main_menu = MainMenu()
    main_menu.menu()
