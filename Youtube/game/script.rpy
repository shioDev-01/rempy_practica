#Personajes
# define (nombre variable) = Character ('nombre a mostrar', color='#codigo')
define p = Character('Pablo', color='#55e6d9')
define n = Character('Nyu', color='#328fdb')

# Con este comando comienza el juego
label start:

    # Añadimos audio con la ruta del archivo y la extension
    play music "audio/BWM/Menu.mp3"

    # Añadir fondo || scene (nombre de la imagen)
    scene fondo

    # Añadir transiciones
    with fade

    # Añadiendo comillas se añade el texto de una
    "Buenas tardes"

    # Añadir imagen personaje || show (nombre de la imagen)
    # Tambien se pueden hacer con variables
    # image (nombre de la variable) = "(nombre de la imagen)"

    # Variable Imagenes
    image pIma = "pablo.png"
    image nIma = "nyu.png"

    show pIma at right
    with fade

    #Para que un personaje hable se pone la variable seguido del texto
    p "Me llamo Pablo"

    show nIma at left
    play sound "audio/SE/object.mp3"
    n "Hey"
    p "Noh vimo"

    # Quitar musica
    stop music

    # Borramos img de la escena
    hide pIma
    with dissolve

    "..."
    n "Jo puta se ha ido"

    show nIma at center
    n "Oye, tu que haces aqui"
    
    #Menu de opciones
    menu: 
        "Mirarte":
            jump mirar

        "Pasaba por aqui":
            jump paseo

    # Terminamos el juego || con los labels de elegir se acaba, no haria falta
    return


# Cont Menu, hay q crear una label por opcion

label mirar:
    n "Eres un poco acosador"
    return

label paseo:
    n "Ah, bueno"
    return