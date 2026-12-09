#___Inclusiones___ __________________________________________________
import time
import os


#===Funciones=== ==================================================

#___LimpiaPantalla___ __________________________________________________
def func_limpiaPantalla():
	os.system("cls" if os.name == "nt" else "clear")
#}


#____________________________________________________________________
#___↓ No en uso___ __________________________________________________



#___CursorTexto___ __________________________________________________
def cursorTexto( direccion, repeticiones=1 ):
	'''
	»Direccion:
		·'\033['+letra: up:A, down:B, left:D, right:C, borraLinea:K, upHome:F, downHome:E
		·Especiales: home:\r
	»Invocación:
		print(cursorTexto('home',1), end="")
	'''
	prefijo = '\033['
	acum = ''
	if( not str(repeticiones).isdigit()):
		print('Error: cursorTexto(): 1:') #no debe ser nro '-' tampoco.
		return
	#}
	repeticiones = str(repeticiones) #asegura para que sea concatenable
	match direccion:
		#•'\033['+letra:
		case 'up':						acum += prefijo + repeticiones + 'A'	# \033[A
		case 'down':					acum += prefijo + repeticiones + 'B'	# \033[B
		case 'left':					acum += prefijo + repeticiones + 'D'	# \033[D	
		case 'right':					acum += prefijo + repeticiones + 'C'	# \033[C
		case 'upHome':				acum += prefijo + repeticiones + 'F'	# \033[F
		case ' downHome':			acum += prefijo + repeticiones + 'E'	# \033[E
		case 'upBorraLinea':	acum += prefijo + repeticiones + 'K'	# \033[K
		#•Especiales (directos sin prefijo ni)
		case 'home':														# \r
			for i in range(int(repeticiones)):
				acum += '\r'											
			#}
		#•
		case _: 							print('Error: cursorTexto(): 2')
	#}
	return acum
#}

#print("\033[F", end="") # sube el cursorTexto una línea y va al inicio de esa línea
#print("\033[F\033[K", end="") # sube el cursorTexto una línea y borra el contenido de esta, luego va al inicio de esa línea
#print("Texto nuevo")      # sobreescribe lo que había ahí

#_
#print('0000000')
#print('1111111')
#print('2222222')
#print('________________')
#print(cursorTexto('home',1), end="")
#print(cursorTexto('up',4), end="")
#print(cursorTexto('right',2), end="")
#print('███', end="")
#print(cursorTexto('down',1), end="")
#print(cursorTexto('home',1), end="")
#print(cursorTexto('right',2), end="")
#print('░░░', end="")
#print(cursorTexto('home',1), end="")
#print(cursorTexto('down',3), end="")
#
#

def func_cursorTexto_off():
	'''Invisibilizar cursorTexto (sinó queda a la derecha)
	'''
	print(f'\033[?25l', end='', flush=True)
#}
def func_cursorTexto_on():
	'''Visibilizar cursorTexto
	'''
	print(f'\033[?25h', end='', flush=True)	
#}
def func_cursorTexto_coord( x, y ):
	'''[!] Coordenadas comienzan en 1, no en 0. Y,X.
		print('x: '+str(x)+' | y: '+str(y))
	'''
	print(f'\033[{y};{x}H', end='', flush=True)
#}



#___Sprite___ __________________________________________________
def func_sringAMatriz( texto ): #modificada para 1 solo estado
	matriz = []
	#_
	#•String
	#_
	#•String a Lista:
	matriz_lineas = texto.splitlines() #~split('\n')  #Devuelve: convierte el String en Lista usando de separador los saltos de linea 
	#Completa lineas con menos caracteres segun la mas larga
	matriz_width = max( len(linea) for linea in matriz_lineas ) #Con 'Expresiones Generadoras'
	matriz_lineas = [linea.ljust(matriz_width) for linea in matriz_lineas]
	#Elimino 1er y última si solo tienen las comillas.
	if not matriz_lineas[0].strip() : #Falsy: espacio, vacio, salto.
		matriz_lineas.pop(0)
	#}
	if not matriz_lineas[len(matriz_lineas)-1].strip(): #Falsy: espacio, vacio, salto.
		matriz_lineas.pop(len(matriz_lineas)-1)
	#}
	#_
	#•Lista a Matriz:
	matriz = [ list(linea) for linea in matriz_lineas ] #list(linea) convierte el string de la linea en una Lista (1 celda cada caracter).
	#print('alto '+str(len(matriz)))
						#Muestra
							#acum = ''
							#for yy, linea in enumerate(matriz): # print('matriz_lineas: '+str(yy)+ ', '+str(linea))
							#	for xx, celdaColumna in enumerate(linea): #print('matriz_celda: '+str(xx)+ ', '+str(celdaColumna))
							#		#acum += f'y:{yy}, x:{xx} {celdaColumna}\n' 
							#		func_cursorTexto_coord( xx+1, yy+1 ) #posiciona cursorTexto #+1 porque coordenadas de pantalla empiezan en 1 no es 0 como las listas.
							#		print(celdaColumna, end='')
							#print('acum: '+acum)
						#/
	return matriz
#}

def func_inicializa_sprite( sprite_str ):
	'''color #[Ej] '38;2;0;255;255' #falta: COLOR_PREFIJO = "\033["; COLOR_SUFIJO = "m"; COLOR_RESET = COLOR_PREFIJO+"0"+COLOR_SUFIJO 
	'''
	sprite_matriz = func_sringAMatriz( sprite_str )
	#vt = 1
	#hz = 30
	#sprite_1_posicion = [0,0]
	#[x] dentro de funcion de dibujo: reset_ansi = '\033[0m'
	#
	return sprite_matriz
#}

def func_imprime_sprite( sprite_matriz, color=None, degradeOscurece=None ):
	#COLOR_PREFIJO = "\033["
	#COLOR_SUFIJO =  "m"
	#COLOR_RESET =   COLOR_PREFIJO+"0"+COLOR_SUFIJO
	#reset_ansi = '\033[0m'
	#"\033[" "m" x '\033[0m'
	#•Color:
	COLOR_PREFIJO_local = "\033["
	COLOR_SUFIJO_local = "m"
	COLOR_RGB_PREFIJO_local = '38;2;'
	COLOR_RESET_local = COLOR_PREFIJO_local + "0" + COLOR_SUFIJO_local
	if not color: #Falsy: None, False, 0
		COLOR_RGB_WHITE_1_local = '255;255;255'
		color = COLOR_RGB_WHITE_1_local
						#else:
						#	if type(color) == str:
						#		color = [ color, color ]
						#	elif type(color) == list:
						#		color = [ color[0], color[1] ]
						#	else:
						#		print ('[Error] sprite_anima_2estados() color tipo')
	#}
	#print ('color '+str(color))
	#•Color pleno o Degradé
	if degradeOscurece:
		#•Degradé (a):
		colorRGBCadaUno = color.split(';')
		colorRGBCadaUno = [ int(c) for c in colorRGBCadaUno ]
		#colorRGBCadaUno = [int(c) for c in color.split(';')]
		colorRGBCadaUno_colorBajo = [c - degradeOscurece for c in colorRGBCadaUno]
		#print('colorRGBCadaUno: '+str(colorRGBCadaUno))
		#print('colorRGBCadaUno_colorBajo: '+str(colorRGBCadaUno_colorBajo))
		colorRGB_enIteracion = [None,None,None] #provisorio para cada iteración se sobreescribe, sus campos seran [R,G,B] de color actuas.
		cantidadIteraciones = len(sprite_matriz) #[=] sprite_matriz_height
		for rgb in range(3):
			colorRGB_pasoPorCadaIteracion = [(a - b)/cantidadIteraciones for a, b in zip(colorRGBCadaUno, colorRGBCadaUno_colorBajo)]
		#}
	#}
	#_/
	#Imprime en posicion que está
	sprite_matriz_width = len(sprite_matriz[0]) #todas las filas deben tener igual cantidad de celdas.
	flag_yaNo1erFila = False
	for i,yy in enumerate(sprite_matriz):
		if flag_yaNo1erFila:
			print( cursorTexto('left',sprite_matriz_width) + cursorTexto('down',1), end="" )
		else: flag_yaNo1erFila = True
		#}
		#•Color pleno o Degradé
		if degradeOscurece:
			#•Degradé (b):
			for rgb in range(3):
				#colorRGB_enIteracion = [str(a - …) for a, b in zip(colorRGBCadaUno, colorRGBCadaUno_colorBajo)]
				colorRGB_enIteracion[rgb] = int(colorRGBCadaUno[rgb]) - (int(colorRGB_pasoPorCadaIteracion[rgb]) * i)
				colorRGB_enIteracion[rgb] = str( max(0, colorRGB_enIteracion[rgb]) )
							#[=]
							#colorRGB_enIteracion[i][0] = colorRGBCadaUno[0] - colorRGBCadaUno_colorBajo[0]
							#colorRGB_enIteracion[i][1] = colorRGBCadaUno[1] - colorRGBCadaUno_colorBajo[1]
							#colorRGB_enIteracion[i][2] = colorRGBCadaUno[2] - colorRGBCadaUno_colorBajo[2]
			#}
			colorEnIteracion_str = ';'.join(colorRGB_enIteracion)
			color_parteIzq = COLOR_PREFIJO_local + COLOR_RGB_PREFIJO_local + colorEnIteracion_str + COLOR_SUFIJO_local
			color_parteDer = COLOR_RESET_local
			#print('→ :'+colorEnIteracion_str)
		else:
			#•Color pleno
			color_parteIzq = COLOR_PREFIJO_local + COLOR_RGB_PREFIJO_local + color + COLOR_SUFIJO_local
			color_parteDer = COLOR_RESET_local
		#}
		#_/
		for xx in yy:
			#print('»celda→ '+str(xx))
			#print(str(xx),end="")
			#print("\033[" + color + "m" + str(xx) + '\033[0m',end="")
			print( color_parteIzq + str(xx) + color_parteDer, end="" )
		#}
	#}
#}
def func_imprime_sprite_posYRelativaXAbsoluta( sprite_matriz, x, y, color=None, degradeOscurece=None ): #estado
	'''
	Ubica cursorTexto, dibuja, y retorna a posición previa.
	relativa desde linea de cursorTexto (y), pero absoluta desde home (x)(izq)
	x,y: pueden ser (+) down o right; (-): up o left
	'''
	#x = x_referencia
	#y = y_referencia
	sprite_matriz_height = len(sprite_matriz)
	sprite_matriz_width = len(sprite_matriz[0]) #todas las filas deben tener igual cantidad de celdas.
	y_reubicacion = abs(y + sprite_matriz_height) + 1
	x_reubicacion = abs(x + sprite_matriz_width) #+1 #+1?
	#print('x_reubicacion: '+str(x_reubicacion))
	#
	#print(Inc_Funciones.cursorTexto('home',1), end="")
	#•Ubica previo a dibujar Sprite
	#print('▼',end="")
	if x < 0: print(cursorTexto('left',abs(x)), end="")
	else:     print(cursorTexto('right',abs(x)), end="")
	if y < 0: print(cursorTexto('up',abs(y)), end="")
	else:     print(cursorTexto('down',abs(y)), end="")
	#}
	#•Dibuja Sprite
	#print('►',end="")
	func_imprime_sprite( sprite_matriz, color, degradeOscurece ) #, estado
	#•Re-Ubica luego a dibujar Sprite
	if x < 0: print(cursorTexto('right',x_reubicacion), end="")
	else:     print(cursorTexto('left',x_reubicacion), end="")
	if y < 0: print(cursorTexto('down',y_reubicacion), end="")
	else:     print(cursorTexto('up',y_reubicacion), end="")
	#print('▲',end="")
#}

#def func_imprime_sprite_posAbsoluta( sprite_matriz, estado, x, y ):
##}

#def func_cursorTexto_coord_imprime_matriz_sprite( sprite_matriz, color ):
	#sprite_posicion= # posicion en que está el cursorTexto
	
	#pos_actual_x = perpersonaje_posicion_orientacion[0]
	#pos_actual_y = perpersonaje_posicion_orientacion[1]
	#pos_pretendida_x = pos_actual_x #default
	#pos_pretendida_y = pos_actual_y #default

	#pos_x = sprite_posicion[0]
	#pos_y = sprite_posicion[1]
	#for yy, fila in enumerate(sprite_matriz):
	#	#print(f'y contenido {yy} {fila}')
	#	for xx, celda in enumerate(fila):
	#							#→Sigo aca
	#							#Recupera fondo en celda que abandona
	#							#Celda nueva
	#							#print(f'x celda {xx} {celda}')
	#		func_cursorTexto_coord( pos_x + xx, pos_y + yy ) #posiciona cursorTexto
	#							#print(color+celda+reset_ansi, end='')
	#		print('*')
	#	#}
	##}
#}
#def func_dibuja_sprite( sprite_matriz,color, sprite_posicion):
#	func_cursorTexto_coord_imprime_matriz_sprite(sprite_matriz,color,sprite_posicion)
##}

def func_sprite_anima_2estados( sprite_matriz, x, y, t, d=None, color=None, degradeOscurece=None ):
	'''
	[Parametros]
	·matriz (sprite de 2 estados),
		·mueve_x, mueve_y,
		·tiempo (segundos),
	·duracion (segundos, 0:infinito).
	'''
	#[x]if not d: #Falsy: None, False, 0
	if d == None: #Falsy: None, False, 0
		#indefinido
		d = 60 #1 min [por ahora]
	#}
	#if 0: no hace animación
	#
	if d == 0: #no hace animación
		func_imprime_sprite_posYRelativaXAbsoluta( sprite_matriz[0], x, y, color, degradeOscurece )
	else: #hace animación
		pasos_max = d/t
		paso_cont = 0
		while paso_cont <pasos_max:
			paso_cont += 1
			if paso_cont/2 == int(paso_cont/2):
				func_imprime_sprite_posYRelativaXAbsoluta( sprite_matriz[0], x, y, color, degradeOscurece )
			else:
				func_imprime_sprite_posYRelativaXAbsoluta( sprite_matriz[1], x, y, color, degradeOscurece )
			#}
			time.sleep( t )	#segs#
		#}
	#}
#}

def func_sprite_ejecucionA( flag_yaNo1erIteracionMenu, spriteConEstados_matriz, colorRGB, x=None, y=None ):
	spriteMenu_velocidad = .2
	if flag_yaNo1erIteracionMenu:
		spriteMenu_duracion = 0
	else:
		flag_yaNo1erIteracionMenu = True
		spriteMenu_duracion = 1.5
	#}
	if not x: x = 39
	if not y: y = -7
	func_sprite_anima_2estados( spriteConEstados_matriz, x, y, spriteMenu_velocidad, spriteMenu_duracion, colorRGB, 180 ) #sprite de 2 estados: matriz, mueve_x, mueve_y, tiempo (segundos), duracion (segundos, 0:infinito), color, degradeOscurece.
#}
