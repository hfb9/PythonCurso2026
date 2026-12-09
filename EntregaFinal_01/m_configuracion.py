
#___Inclusiones___ __________________________________________________
from m_constantes import *              #Constantes Globales. Antes que funciones (pueden requerir estas constantes).
from m_color import *                   #Funciones Color. Antes de 'm_configuracion.py'
#[x]from m_vista import *                   #Tablas, Cuadros contenedores de texto, Color, etc.



#___Configuración___ __________________________________________________

#___Ruta___
'''
[Uso]
	ArchivoConRuta = BASE / NombreArchivoSinRuta
	«=» ArchivoConRuta = BASE.joinpath(NombreArchivoSinRuta)
archivo_01 = 'productos.db' #sin ruta 'nombre.extension'.
'''



#___Vista___
ancho_pantalla = 89

tablaAnchoCol_gd = 23
tablaAnchoCol_md = 13
tablaAnchoCol_ch = 9
tablaAnchoCol_xs = 3
caracteresAlphanumExtra = ' _.,@'

grilla_acho_columnas = {
	KEY_ID        : tablaAnchoCol_xs,
	KEY_NOMBRE    : tablaAnchoCol_md,
	KEY_DESC      : tablaAnchoCol_gd,
	KEY_CANT      : tablaAnchoCol_ch,
	KEY_PRECIO    : tablaAnchoCol_ch,
	KEY_CATEGORIA : tablaAnchoCol_md
}


#___Variables Globales___
#String para comentarios repetitivos en pantalla:
str_mensaje_ErrorIngresoNumericoInt      = '·Ingreso inválido: Dato debe ser '+func_color_rgb('Número Entero', None, BOLD)+'.'
str_mensaje_ErrorIngresoNumericoReal     = '·Ingreso inválido: Dato debe ser '+func_color_rgb('Número Real', None, BOLD)+'.'
str_mensaje_ErrorIngresoAlfanumerico     = '·Ingreso inválido: Dato debe ser '+func_color_rgb('Alfanumérico', None, BOLD) + ' ' + func_color_rgb('(A-Za-z0-9'+caracteresAlphanumExtra+')', COLOR_RGB_GREY_1, None)+'.'
str_mensaje_ErrorListaSinProductos       = '[!] No hay productos aún'
#
str_comentario_separador                 = '\n'
str_comentario_bullet                    = '└►'
str_comentario_vacio_paraAtras           = str_comentario_bullet + '[Enter](vacío): para volver Atrás'
str_comentario_vacio_paraAtrasOMenu      = str_comentario_bullet + '[Enter](vacío) o "-0": para volver Atrás/Menú'
str_comentario_guionlist_paraPreverLista = str_comentario_bullet + '"-list": para previsualizar Lista completa'
str_comentario_guion0_paraMenuRaiz       = str_comentario_bullet + '"-0": para volver a Menú'
#
str_mensaje_detieneHastaEnterVaAMenu      = str_comentario_bullet + '[Enter] para volver a Menú'
str_mensaje_detieneHastaEnterVaAProseguir = str_comentario_bullet + '[Enter] para seguir'
#[Uso]
# str_comentario_vacio_paraAtrasOMenu
# str_comentario_vacio_paraAtrasOMenu + str_comentario_separador + str_comentario_guionlist_paraPreverLista
# str_comentario_vacio_paraAtras  + str_comentario_separador + str_comentario_guion0_paraMenuRaiz
#/


#___Menú principal___
menu = {
	'1': 'Agregar producto',
	'2': 'Mostrar productos',
	'3': 'Buscar (por Nombre)',
	'4': 'Eliminar producto (Nombre > Id)',
	'5': 'Actualizar [en proceso]',
	#'6': 'Buscar (por Categoría o Precio)(opcional)',
	#'5': 'Cargar '+func_color_rgb('desde archivo',COLOR_RGB_GREY_1,None),
	#'6': 'Guardar '+func_color_rgb('en archivo',COLOR_RGB_GREY_1,None),
	#'7': 'Vaciar '+func_color_rgb('Lista de Productos',COLOR_RGB_GREY_1,None),
	#[x]'9': 'Crear Tabla '+func_color_rgb('(si aún existe)',COLOR_RGB_GREY_1,None),
	'0': 'Salir'
}
#[x] '3': 'Buscar (por id)', #Consigna


					#[x][Antiguo]
					#	[Matriz] Principal
					# Productos[][]
					#	Lista de la cual 
					# 	Cada Registro será un producto
					# 	Formado por una Sublista
					#		Con los Campos: 0:Nombre; 1:Categoria; 2:Precio
					#_
					#[Estructura]
					# Productos = [
					#		['nombre1','categoria1',10],
					#		['nombre2','categoria2',20],
					#		…
					#	]
					#_/



#___Sprites___ __________________________________________________

spaceInv_A_est0 = '''
  ▄██▄  
▄█▀██▀█▄
▀█▀██▀█▀
▀▄    ▄▀
'''
spaceInv_A_est1 = '''
  ▄██▄  
▄█▀██▀█▄
▀▀█▀▀█▀▀
▄▀▄▀▀▄▀▄
'''
spaceInv_B_est0 = '''
  ▀▄   ▄▀  
 ▄█▀███▀█▄ 
█▀███████▀█
▀ ▀▄▄ ▄▄▀ ▀
'''
spaceInv_B_est1 = '''
▄ ▀▄   ▄▀ ▄
█▄█▀███▀█▄█
▀█████████▀
 ▄▀     ▀▄ 
'''
#___/