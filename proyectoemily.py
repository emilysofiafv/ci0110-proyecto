#tablero = []
#for i in range (0,8):
    #fila = []
    #for j in range (0,8):
      #  fila.append('~')
  #  tablero.append(fila)
#print(tablero)
def crear_tablero():
    tablero = []
    for i in range(8):
        fila = []
        for j in range(8):
            fila.append('~')
        tablero.append(fila)
    return tablero


def mostrar_tablero(matriz):
    cadena = ''
    letras = ['A |','B |','C |','D |','E |','F |','G |','H |']

    cadena += '    1     2    3    4   5    6    7    8  \n'

    for i in range(8):
        cadena += letras[i] + ' '
        
        for j in range(8):
            cadena += matriz[i][j] + ' ' + ' | '
        
        cadena += '\n'

    print(cadena)
tablero = crear_tablero()
mostrar_tablero(tablero)