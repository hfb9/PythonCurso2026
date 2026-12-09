#│-▀▄■▄■▄▀-├─────────────────────────────────────────────────┤-▀▄■▄■▄▀-│
#│  ▀▄▀▄▀  │ Alumno: Hernán Biglieri | 2026 2do cuatrimestre │  ▀▄┴▄▀  │
#│─ ▀ ─ ▀ ─├────────────────────────┤ TP Final ¦ v.26.12.08a ┤-▄▼\▀/▼▄-│

#___Inclusiones___ __________________________________________________
#[x] import os
#[x] import time                        #Delay, Contadores de tiempo, etc.
from m_constantes import *              #Constanes Globales. Antes que funciones (pueden requerir estas constantes).
from m_color import *                   #Funciones Color. Antes de 'm_configuracion.py'.
from m_configuracion import *           #Parametros iniciales, Variables Globales, etc.
from m_funciones_variasH import *       #…
#[x] import m_persistenciaEnArchivoTxt  #En Versión proyecto mitad de cursada.
from m_navegacionMenuOpciones import *  #Procesos de cada opción de menú elegida.
#[no desde aquí]import m_db                             #Proyecto TP.
#[no desde aquí]import m_procesos_crud                  #Proyecto TP.
import m_funciones_graficosH            #Movimiento de cursor, Limpia pantalla, Dibujo Ascii, etc.
from m_vista import *                   #Tablas, Cuadros contenedores de texto, etc.
#[no desde aquí]from m_db import *                      #Conexion DB, etc.



#___Provisorios___ __________________________________________________
#…


#___Inicializacion___ __________________________________________________

#___Rutas___


#___Sprite___
#spaceInv_A_colorRGB = COLOR_RGB_CIAN_1 #sin COLOR_PREFIJO = "\033["; COLOR_SUFIJO = "m"; COLOR_RGB_PREFIJO = '38;2;' COLOR_RESET = COLOR_PREFIJO+"0"+COLOR_SUFIJO 
#spaceInv_A_conEstados_matriz = [[],[]]
#spaceInv_A_conEstados_matriz[0] = m_funciones_graficosH.func_inicializa_sprite( spaceInv_A_est0 )
#spaceInv_A_conEstados_matriz[1] = m_funciones_graficosH.func_inicializa_sprite( spaceInv_A_est1 )



#___Ejecucion___ __________________________________________________

#Si no existe la tabla la crea
dbProceso_creaTabla_productos( DB_ARCHIVO_NOMBRE, DB_TABLA_NOMBRE )

#┌W0
flag_terminarEjecucion = False
flag_yaNo1erIteracionMenu = False
while not flag_terminarEjecucion:
	#[#Anchor_W0]
	m_funciones_graficosH.func_limpiaPantalla()
	func_header() #Rótulo (autor, fecha, etc)
	func_imprimeMenu( menu )
	#┌Sprite decorativo. Va despues de imprimir Menú. (se puede quitar).
	#	[Notas]solo en pantalla ancha, sino imprime mal
	#m_funciones_graficosH.func_sprite_ejecucionA( flag_yaNo1erIteracionMenu, spaceInv_A_conEstados_matriz, spaceInv_A_colorRGB )
	#└/
	menu_opcion_elegida = input('Elija una opción: ').strip()
	match(menu_opcion_elegida):
		case '1': #'1. Agregar producto'
			opcionMenu_agregarProducto()
		case '2': #'2. Mostrar productos'
			opcionMenu_listarProductos()
		case '3': #'3. Buscar (por Nombre)'
			opcionMenu_buscarPorNombre()
		case '4': #'4. Eliminar producto'
			opcionMenu_eliminar()
		case '5': #'5. Actualizar'
			opcionMenu_actualizar()
		#case '6': #'6. Buscar (por Categoría y Precio)'
		case '0': #'0. Salir'
			flag_terminarEjecucion = opcionMenu_salir()
			continue #Al retomar while y encontrar flag_terminarEjecucion == True sale
		case _:
			if menu_opcion_elegida != '':
				print('\n'+func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ')
				print('·Opción invalida, vuelva a intentar.')
				func_detieneHastaPulsarEnter()
			#else: Simplemente retoma bucle, sin mensaje de error.
	#}			
	
#} /while

print(func_color_rgb(f'[v] Ejecución Terminada',COLOR_RGB_BLUE_1,None))
#[ver] cerrar_conexion()
#m_funciones_graficosH.func_sprite_ejecucionA( flag_yaNo1erIteracionMenu, spaceInv_A_conEstados_matriz, spaceInv_A_colorRGB, 32, -7 )
#print('CHAU')
exit()
