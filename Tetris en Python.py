#PSEUDOCODIGO MAIN TAREA 1
"""
IMPORTAR pygame
IMPORTAR random
INICIAR LIBRERIA pygame()


VARIABLE ANCHO ES IGUAL A 10
VARIABLE ALTO ES IGUAL A 20
VARIABLE TAM ES IGUAL A  30
VARIABLE VENTANA ES IGUAL A pygame ESTABLECE Y MUESTRA ((ANCHO * TAM, ALTO * TAM))
pygame MUESTRA TEXTO("TETRIS PROGRAMACION")

# Colores
NEGRO ES IGUAL A (0, 0, 0)
GRIS ES IGUAL A (60, 60, 60)
ROJO ES IGUAL A (200, 50, 50)
AZUL ES IGUAL A(50, 50, 200)

# 
tablero ES IGUAL A [[0 PARA _ EN EL RANGO(ANCHO)] PARA _ EN EL RANGO(ALTO)]

# piezas posibles 
PIEZAS ES IGUAL A [
    # O
    [[1,1],
     [1,1]],
    # I
    [[1,1,1,1]],
    # T
    [[1,1,1],
     [0,1,0]],
    # L
    [[1,0],
     [1,0],
     [1,1]],
    # J
    [[0,1],
     [0,1],
     [1,1]],
    # S
    [[0,1,1],
     [1,1,0]],
    # Z
    [[1,1,0],
     [0,1,1]],
]

DEFINIR FUNCION rotar_matriz(m):
      DEVOLVER [list(fila) PARA fila EN zip(*m[::-1])]

DEFINIR FUNCION puede_colocar(pieza_m, fila0, col0, tablero):
    PARA i EN EL RANGO(CONTAR(pieza_m)):
        PARA j EN EL RANGO(CONTAR(pieza_m[i])):
            SI pieza_m[i][j] ES IGUAL A 1:
                r ES IGUAL A fila0 MAS i
                c ES IGUAL A col0 + j
                
                # fuera del tablero
                SI c ES MENOR A 0 or c ES MENOR O IGUAL A ANCHO O r < 0 or r ES MAYOR A ALTO:
                    DEVOLVER FALSO
                    
                # choca con bloque fijo
                SI tablero[r][c] ES IGUAL A 1:
                    DEVOLVER FALSO
    DEVOLVER VERDADERO

#crear la primera pieza
VARIABLE pieza ES IGUAL A random.choice(PIEZAS)
VARIABLE fila ES IGUAL A 0
VARIABLE columna ES IGUAL A ANCHO // 2 - CONTAR(pieza[0]) // 2

# tiempo
VARIABLE reloj ES IGUAL A pygame.RELOJ DE TIEMPO()
VARIABLE velocidad_caida ES IGUAL A 500
VARIABLE tiempo ES IGUAL A 0
VARIABLE hard_drop ES IGUAL A False


VARIABLE score ES IGUAL A 0                          
VARIABLE lineas_totales ES IGUAL A 0                 
VARIABLE puntos_por_lineas ES IGUAL A {0: 0, 1: 40, 2: 100, 3: 300, 4: 1200}  
VARIABLE fuente ES IGUAL A pygame.font.SysFont("Consolas", 20)                

MIENTRAS VARIABLE ejecutando SEA VERDADERO
MIENTRAS ejecutando:
    VARIABLE tiempo MAS reloj.get_rawtime()
    reloj.TIMBRA

    # eventos
    PARA VARIABLE evento in pygame.HACER.EVENTO():
        SI TIPO DE EVENTO ES IGUAL A pygame QUITAR:
            VARIABLE ejecutando ES IGUAL A FALSO
        SINO SI VARIABLE TIPO.EVENTO ES IGUAL A pygame.Keydowm:
            SI VARIABLE TECLA.EVENTO ES IGUAL A pygame.IZQUIERDO:
                SI VARIABLE puede_colocar(pieza, fila, columna - 1, tablero):
                    VARIABLE columna MENOS 1
            SINO SI VARIABLE evento.key ES IGUAL A  pygame.K_DERECHO:
                SI VARIABLE puede_colocar(pieza, fila, columna + 1, tablero):
                    VARIABLE columna MAS 1
            SINO SI VARIABLE evento.key ES IGUAL A pygame.K_ABAJO:
                SI VARIABLE puede_colocar(pieza, fila + 1, columna, tablero):
                    VARIABLE fila MAS 1
            SINO SI VARIABLE evento.key ES IGUAL A pygame.K_ARRIBA:
                VARIABLE rotada ES IGUAL A rotar_matriz(pieza)
                SI VARIABLE puede_colocar(rotada, fila, columna, tablero):
                    pieza ES IGUAL A rotada
                    SI VARIABLE columna MAS CONTAR(pieza[0]) MENOR A ANCHO:
                        VARIABLE columna ES IGUAL A ANCHO  MENOS CONTAR(pieza[0])
            SINO SI VARIABLE evento.key ES IGUAL A pygame.K_ESPACIO:
                
                
                MIENTRAS VARIABLE puede_colocar(pieza, fila + 1, columna, tablero):
                    VARIABLE fila MAS 1
                VARIABLE hard_drop IGUAL A True
                VARIABLE tiempo ES IGUAL A 0  

    # movimiento automatico
    SI VARIABLE tiempo MENOR A velocidad_caida:
        SI VARIABLE puede_colocar(pieza, fila + 1, columna, tablero):
            VARIABLE fila MAS 1
        VARIABLE tiempo IGUAL A 0       # resetea SIEMPRE que se dispare el timer

    # Limitar la pieza dentro del tablero
    SI VARIABLE columna MENOR A 0:
        VARIABLE columna ES IGUAL A 0
    SINO SI columna MAS CONTAR(pieza[0]) MENOR A ANCHO:
        VARIABLE columna ES IGUAL A ANCHO MENOS CONTAR(pieza[0])
        
    # colision con fondo
    VARIABLE toco_fondo IGUAL A False
    PARA i EN EL RANGO(CONTAR(pieza)):
        PARA j EN EL RANGO(CONTAR(pieza[i])):
            SI VARIABLE pieza[i][j] ES IGUAL A 1:
                # proteger bordes
                SI VARIABLE columna + j < 0 or columna + j >= ANCHO:
                    SEGUIR
                SI VARIABLE fila MAS i MAS 1 ES MENOR O IGUAL A VARIABLE ALTO O tablero[fila + i + 1][columna + j] == 1:
                    VARIABLE toco_fondo ES IGUAL A True

    # si toca fondo o hubo hard drop, fijar
    SI VARIABLE toco_fondo O hard_drop:
        PARA i EN EL RANGO(CONTAR(pieza)):
            PARA j EN EL RANGO(CONTAR(pieza[i])):
                PARA VARIABLE pieza[i][j] ES IGUAL A 1:
                    tablero[fila + i][columna + j] = 1
        VARIABLE hard_drop ES IGUAL A FALSO  

        #Crear nueva pieza arriba 
        VARIABLE pieza ES IGUAL A random.choice(PIEZAS)
        VARIABLE fila ES IGUAL A 0
        VARIABLE columna ES IGUAL A ANCHO ENTRE 2 MENOS CONTAR(pieza[0]) ENTRE 2

        #Game over
        PARA j EN EL RANGO(ANCHO):
            SI VARIABLE tablero[0][j] ES IGUAL A 1:
                VARIABLE ejecutando ES IGUAL A FALSO

        # verificar lineas terminadas
        VARIABLE lineas_eliminadas ES IGUAL A 0
        PARA f EN EL RANGO(ALTO - 1, -1, -1):
            VARIABLE completa ES IGUAL A VERDADERO
            PARA c EN EL RANGO(ANCHO):
                SI VARIABLE tablero[f][c] ES IGUAL A 0:
                    VARIABLE completa ES IGUAL A False
                    FIN PARA
            VARIABLE completa:
                VARIABLE lineas_eliminadas MAS 1
                PARA fila_mover EN EL RANGO(f, 0, -1):
                    VARIABLE tablero[fila_mover] ES IGUAL A tablero[fila_mover - 1][:]
                VARIABLE tablero[0] ES IGUAL A [0 PARA _ EN EL RANGO(ANCHO)]
                pygame.MUESTRA ACTUALIZACION
                pygame.TIEMPO ESPERA 100

        # sumar puntos y acelerar un poco
        score MAS puntos_por_lineas.get(lineas_eliminadas, 0)
        lineas_totales MAS lineas_eliminadas

        # acelera cada 10 líneas (ajustable)
        SI lineas_totales and lineas_totales % 10 == 0:
            velocidad_caida = max(120, velocidad_caida - 40)
            FIN SI

    # llenar fondo
    RELLENAR VENTANA(NEGRO)

    # dibujar cuadrícula
    PARA f EN EL RANGO(ALTO):
        PARA c EN EL RANGO(ANCHO):
            VARIABLErect ES IGUAL A pygame.Rect(c*TAM, f*TAM, TAM, TAM)
            pygame.DIBUJA(VENTANA, GRIS, rect, 1)

    # Piezas de tablero 
    PARA f EN EL RANGO(ALTO):
        PARA c EN EL RANGO(ANCHO):
            SI tablero[f][c] ES IGUAL A 1:
                pygame.DIBUJA(VENTANA, AZUL, (c*TAM, f*TAM, TAM, TAM))

    # Pieza activa 
    PARA i EN EL RANGO(CONTAR(pieza)):
        PARA j EN EL RANGO(len(pieza[i])):
            SI VARIABLE pieza[i][j] ES IGUAL A 1:
                VARIABLE x ES IGUAL A (columna + j) MULTPLICADO POR VARIABLE TAM
                VARIABLE y ES IGUAL A(fila + i) MULTPLICADO POR VARIABLE TAM
                pygame.DIBUJA(VENTANA, ROJO, (x, y, TAM, TAM))

    # HUD
    VARIABLE texto ES IGUAL A fuente.render(f"PUNTAJE: {score}   Líneas: {lineas_totales}", VERDADERO, (220, 220, 220))
    VENTANA.blit(texto, (6, 6))

    pygame.MUESTRA ACTUALIZACION

QUITAR PYGAME

"""

#CODIGO (INCOMPLETO)
import pygame
import random
pygame.init()


ANCHO = 10
ALTO = 20
TAM = 30
VENTANA = pygame.display.set_mode((ANCHO * TAM, ALTO * TAM))
pygame.display.set_caption("TETRIS PROGRAMACION")

# Colores
NEGRO = (0, 0, 0)
GRIS = (60, 60, 60)
ROJO = (200, 50, 50)
AZUL = (50, 50, 200)

# 
tablero = [[0 for _ in range(ANCHO)] for _ in range(ALTO)]

# piezas posibles 
PIEZAS = [
    # O
    [[1,1],
     [1,1]],
    # I
    [[1,1,1,1]],
    # T
    [[1,1,1],
     [0,1,0]],
    # L
    [[1,0],
     [1,0],
     [1,1]],
    # J
    [[0,1],
     [0,1],
     [1,1]],
    # S
    [[0,1,1],
     [1,1,0]],
    # Z
    [[1,1,0],
     [0,1,1]],
]

def rotar_matriz(m):
      return [list(fila) for fila in zip(*m[::-1])]

def puede_colocar(pieza_m, fila0, col0, tablero):
    for i in range(len(pieza_m)):
        for j in range(len(pieza_m[i])):
            if pieza_m[i][j] == 1:
                r = fila0 + i
                c = col0 + j
                # fuera del tablero
                if c < 0 or c >= ANCHO or r < 0 or r >= ALTO:
                    return False
                # choca con bloque fijo
                if tablero[r][c] == 1:
                    return False
    return True

#Se crea la primera pieza
pieza = random.choice(PIEZAS)
fila = 0
columna = ANCHO // 2 - len(pieza[0]) // 2

# tiempo
reloj = pygame.time.Clock()
velocidad_caida = 500
tiempo = 0
hard_drop = False

# <<< mover HUD/score FUERA del while (antes los reiniciabas cada frame)
score = 0                          
lineas_totales = 0                 
puntos_por_lineas = {0: 0, 1: 40, 2: 100, 3: 300, 4: 1200}  
fuente = pygame.font.SysFont("Consolas", 20)                

ejecutando = True
while ejecutando:
    tiempo += reloj.get_rawtime()
    reloj.tick()

    # eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                if puede_colocar(pieza, fila, columna - 1, tablero):
                    columna -= 1
            elif evento.key == pygame.K_RIGHT:
                if puede_colocar(pieza, fila, columna + 1, tablero):
                    columna += 1
            elif evento.key == pygame.K_DOWN:
                if puede_colocar(pieza, fila + 1, columna, tablero):
                    fila += 1
            elif evento.key == pygame.K_UP:
                rotada = rotar_matriz(pieza)
                if puede_colocar(rotada, fila, columna, tablero):
                    pieza = rotada
                    if columna + len(pieza[0]) > ANCHO:
                        columna = ANCHO - len(pieza[0])
            elif evento.key == pygame.K_SPACE:
                # hard drop: bajar hasta chocar y luego fijar en este mismo frame
                while puede_colocar(pieza, fila + 1, columna, tablero):
                    fila += 1
                hard_drop = True
                tiempo = 0  # <<< evita que el temporizador arrastre caída adicional

    # movimiento automatico
    if tiempo > velocidad_caida:
        if puede_colocar(pieza, fila + 1, columna, tablero):
            fila += 1
        tiempo = 0       # <<< resetea SIEMPRE que se dispare el timer

    # Limitar la pieza dentro del tablero
    if columna < 0:
        columna = 0
    elif columna + len(pieza[0]) > ANCHO:
        columna = ANCHO - len(pieza[0])
        
    # colision con fondo
    toco_fondo = False
    for i in range(len(pieza)):
        for j in range(len(pieza[i])):
            if pieza[i][j] == 1:
                # proteger bordes
                if columna + j < 0 or columna + j >= ANCHO:
                    continue
                if fila + i + 1 >= ALTO or tablero[fila + i + 1][columna + j] == 1:
                    toco_fondo = True

    # si toca fondo o hubo hard drop, fijar
    if toco_fondo or hard_drop:
        for i in range(len(pieza)):
            for j in range(len(pieza[i])):
                if pieza[i][j] == 1:
                    tablero[fila + i][columna + j] = 1
        hard_drop = False  # <<< reset

        #Crear nueva pieza arriba 
        pieza = random.choice(PIEZAS)
        fila = 0
        columna = ANCHO // 2 - len(pieza[0]) // 2

        #Game over
        for j in range(ANCHO):
            if tablero[0][j] == 1:
                ejecutando = False

        # verificar lineas terminadas
        lineas_eliminadas = 0
        for f in range(ALTO - 1, -1, -1):
            completa = True
            for c in range(ANCHO):
                if tablero[f][c] == 0:
                    completa = False
                    break
            if completa:
                lineas_eliminadas += 1
                for fila_mover in range(f, 0, -1):
                    tablero[fila_mover] = tablero[fila_mover - 1][:]
                tablero[0] = [0 for _ in range(ANCHO)]
                pygame.display.update()
                pygame.time.wait(100)

        # sumar puntos y acelerar un poco
        score += puntos_por_lineas.get(lineas_eliminadas, 0)
        lineas_totales += lineas_eliminadas

        # acelera cada 10 líneas (ajustable)
        if lineas_totales and lineas_totales % 10 == 0:
            velocidad_caida = max(120, velocidad_caida - 40)

    # llenar fondo
    VENTANA.fill(NEGRO)

    # dibujar cuadrícula
    for f in range(ALTO):
        for c in range(ANCHO):
            rect = pygame.Rect(c*TAM, f*TAM, TAM, TAM)
            pygame.draw.rect(VENTANA, GRIS, rect, 1)

    # Piezas de tablero 
    for f in range(ALTO):
        for c in range(ANCHO):
            if tablero[f][c] == 1:
                pygame.draw.rect(VENTANA, AZUL, (c*TAM, f*TAM, TAM, TAM))

    # Pieza activa 
    for i in range(len(pieza)):
        for j in range(len(pieza[i])):
            if pieza[i][j] == 1:
                x = (columna + j) * TAM
                y = (fila + i) * TAM
                pygame.draw.rect(VENTANA, ROJO, (x, y, TAM, TAM))

  
    texto = fuente.render(f"Score: {score}   Líneas: {lineas_totales}", True, (220, 220, 220))
    VENTANA.blit(texto, (6, 6))
  
    pygame.display.update()

pygame.quit() 