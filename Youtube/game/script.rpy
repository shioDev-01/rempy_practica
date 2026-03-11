#Personajes
# define (nombre variable) = Character ('nombre a mostrar', color='#codigo')
define p = Character('Pablo', color='#6544f7')
define n = Character('Nyu', color='#328fdb')

#Empezamos con las flags, son variables booleanas que se pueden usar para controlar el flujo del juego
default acoso = False
default huevos = False
default borde = False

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
    p "No, adiós"
    n "Como?¿te vas?"
    p "Si tio"
    n "pero-"
    p "Noh vinoh"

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
            #Saltamos a la label mirar, tiene que estar tabulado sino mierda
            jump mirar

        "Pasaba por aqui":
            jump paseo

    # Terminamos el juego || con los labels de elegir se acaba, no haria falta
    return


# Cont Menu, hay q crear una label por opcion

label mirar:
    $ acoso = True
    n "Eres un poco acosador"
    jump segundaInteraccion

label paseo:
    n "Ah, bueno"
    jump segundaInteraccion


label segundaInteraccion:
    if acoso:
        play music "audio/BWM/freddy.mp3"
        n "No te cansaras de fastidiarlo todo?"

        show pIma at left
        p "Como iba a cansarme de esto?"
        n "PABLO?!"
        p "Ven... Escucha..."
        p "Shadow Freddy, vuelta al ruedo-"

        stop music
        n "Espera un momento, tú no te habias ido?"
        p "...."

        hide pIma
        with dissolve

        n "OTRA VEZ?!"

        "Te quedas mirando con cara de circunstancia mientras te replanteas tu vida"
        "Y decides que lo mejor es irte a tu casa a jugar a splatoon"
        "Si, eso es lo mejor"
        "Aunque todos sabemos que no es verdad"

        hide nIma
        with dissolve

        "Mientras vuelves caminando por el parque sientes una extraña sensación detrás de ti"

        menu: 
            "Tengo huevos, voy a ver":
                jump huevos

            "No tengo huevos, salgo corriendo":
                jump sinHuevos


    else:
        n "Que coincidencia, entonces estamos de paseo los dos"
        n "Yo me llamo Nyu, se dice niu, no ñiu~"
        n "Y tu?"

        menu:
            "Deute":
                n "Deute? Que nombre tan raro, pero bueno, es lo que hay"
                n "Oh, mira que tarde, tengo que ir a mi casa corriendo a jugar Deltarune"

                hide nIma
                with dissolve

                "Sin despedirse, dejandote con cara de tonto en medio del parque"
                "Sin nada más que hacer, te vas a tu casa"
                "FINAL NORMAL"
                return

            "A ti que te importa":
                $ borde = True
                n "Pero tu de que vas?"
                jump finalHuevos

        return

label huevos:
    $ huevos = True
    jump finalHuevos


label sinHuevos:
    jump finalHuevos


label finalHuevos:
    if huevos:
        "Con tus huevos en mano te das la vuelta"

        show pIma at center
        play music "audio/BWM/freddy.mp3"

        p "Parece que pablo a vuelto... Espera que es esa musica..."
        p "Ven... Escucha..."
        "Al final te quedas con Pablo cantando en el parque, 
        ya que parece que también te sabes la canción al pie de la letra"
        "FINAL HUEVOS"

        return

    if borde:
        "Nyu no se toma bien tu respuesta y te agarra por las patas"
        "Sin decir nada te carga como un saco y te lleva por el parque en busca de Pablo para ver que hace contigo"
        "FINAL RARETE   "

    #Te faltan huevos
    else:
        "Asustado, intentas salir corriendo pero algo te agarra de las patas"

        show nIma at center

        "Es Nyu"
        "Sin decir nada te carga como un saco y te lleva a su casa, dios sabe para que"
        "FINAL SIN HUEVOS"

        return
