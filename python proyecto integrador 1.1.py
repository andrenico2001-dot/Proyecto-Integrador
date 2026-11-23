#La librería random nos ayuda a generar valores aleatorios
#Se utiliza para colocar las minas en diferentes posiciones del tablero
import random 

#Tamaño del tablero y cantidad de minas en el tablero
#Tiene el valor 8, tendremos 8 filas y 8 columnas
tamano = 8
#Indica la cantidad de minas que tendrá el tablero
num_minas = 10

#Contador de reinicios del tablero, alamacena la cantidad de veces que el tablero se ha reiniciado
reinicios = 0

#def es una palabra reservada que permite crear una función
#Funcion para poder crear las matrices del tablero, que se llama tablero
def tablero ():

    #Matriz que guarda las posiciones de las minas 
    
    minas = [[0 for j in range (tamano)] for i in range (tamano)]

    #Matriz que guarda los números de las casillas
    numeros = [[0 for j in range (tamano)] for i in range (tamano)]

    #Matriz que indica si una casilla esta oculta o descubierta 
    visibilidad  = [[0 for j in range (tamano)] for i in range (tamano)]

    #Selecciona 10 posiciones diferentes para colocar las minas
    posiciones = random.sample(range(64), num_minas)

    #Colocar las minas en la matriz 
    for posicion in posiciones:
        fila = posicion // tamano 
        columna = posicion % tamano
        minas [fila][columna] = 1


    #Calcula cuantas minas hay alrededor de cada casilla
    for i in range (tamano):
        for j in range (tamano):

            contador = 0

            #Revisa las casillas vecinas 
            for f in range (i - 1, i + 2):
                for c in range (j - 1, j + 2):

                    #Comprueba que la posición este dentro del tablero
                     if f >= 0 and f < tamano and c >= 0 and c < tamano:

                       # Si encuentra una mina, aumenta el contador
                       if minas [f][c] == 1:
                           contador = contador + 1

            #Guarda el total de minas alrededor
            numeros [i][j] = contador 

    return minas, numeros, visibilidad

#Función que sirve para mostrar el tablero
def mostrar_tablero (visibilidad, numeros):


    print ("\n 1 2 3 4 5 6 7 8")

    for i in range (tamano):

        # Muestra el número de la fila
        print(i + 1, end= " ")


        for j in range (tamano):

            #Si la casilla esta oculta, se muestra la  ?
            if visibilidad [i][j] == 0:
                print("?", end=" ")

            #Si esta descubierta la casilla muestra su número
            else:
                print(numeros[i][j], end=" ")

        print()

#Función principal del juego
def jugar():

    #La palabra global se usa para poder realizar cambios a la variable llamada reinicios
    # que fue creada en otra función
    global reinicios

    # Crea el primer tablero
    minas, numeros, visibilidad = tablero()

    # Contador de casillas seguras descubiertas 
    descubiertas = 0

    # El juego continua mientras no se descubran todas las casillas seguras
    while descubiertas < 64 - num_minas:

        #Muestra el tablero actualizado
        mostrar_tablero(visibilidad, numeros)
        print("\n Seleccione una casilla")

        # El usuario ingresa la fila y la columna que desea revelar 
        fila = int(input("Ingrese la fila (1-8): ")) - 1
        columna = int(input("Ingrese la columna (1-8): ")) - 1

        #Comprueba que las posiciones esten dentro del tablero
        if fila < 0 or fila >= tamano or columna < 0 or columna >= tamano:
            print("Posicion incorrecta. Intente de nuevo")
            continue

        #Comprueba si la casilla que se selecciono ya fue descubierta
        if visibilidad[fila][columna] == 1:
            print("Esta casilla ya fue descubierta")
            continue

        #Comprueba si la casilla seleccionada tiene una mina
        if minas[fila][columna] == 1:
            print("\n Encontraste una mina")
            print("Tu tablero se reiniciara")

            #Aumenta el contador de reinicios
            reinicios = reinicios + 1
            #Genera un tablero completamente nuevo
            minas, numeros, visibilidad = tablero()
            #Vuelve a comenzar el conteo de casillas descubiertas
            descubiertas = 0

            print("Número de reinicios: ", reinicios)

        else:

          #Marca la casilla como descubierta
          visibilidad[fila][columna] = 1
          #Aumenta el contador de casillas descubiertas
          descubiertas = descubiertas + 1
          #Muestra cuantas minas hay alrededor
          print("Minas alrededor: ", numeros[fila][columna])

    #Cuando se descubren todas las casillas seguras, se acaba el juego
    mostrar_tablero(visibilidad, numeros)

    print("\n Felicidades has descubierto todas las casillas sin minas")
    print("Total de reinicios: ", reinicios)

#Inicia el juego 
jugar ()






             

               
