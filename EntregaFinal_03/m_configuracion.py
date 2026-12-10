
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
ancho_pantalla = 89 #Ancho mínimo para que las tablas/grillas quepan. Usa para Contenedor de Menú, etc.

#Ancho en caracteres, de cada Columna de la Grilla en pantalla): (Valores arbitrarios)
tablaAnchoCol_gd = 23
tablaAnchoCol_md = 13
tablaAnchoCol_ch = 9
tablaAnchoCol_xs = 3

grilla_acho_columnas = {
	KEY_ID          : tablaAnchoCol_xs,
	KEY_NOMBRE      : tablaAnchoCol_md,
	KEY_DESCRIPCION : tablaAnchoCol_gd,
	KEY_CANTIDAD    : tablaAnchoCol_ch,
	KEY_PRECIO      : tablaAnchoCol_ch,
	KEY_CATEGORIA   : tablaAnchoCol_md
}
#Para Actualización seleccionando campo a modificar
grilla_campos_tipo = {
	KEY_ID          : 'int',
	KEY_NOMBRE      : 'alphanum',
	KEY_DESCRIPCION : 'alphanum',
	KEY_CANTIDAD    : 'int',
	KEY_PRECIO      : 'real',
	KEY_CATEGORIA   : 'alphanum'
}

grilla_campos_tipo[KEY_NOMBRE]

#___Validación___
caracteresAlphanumExtra = ' _.,@'



#___String para Mensajes repetitivos en pantalla___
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
	'2': 'Listar productos',
	'3': 'Buscar (por Nombre)',
	'4': 'Eliminar producto (Nombre > Id)',
	'5': 'Modificar producto (cualquier campo)',
	'0': 'Salir'
}
#[x]Quitadas
	#'6': 'Buscar (por Categoría o Precio)(opcional)',
	#'9': 'Crear Tabla '+func_color_rgb('(si aún existe)',COLOR_RGB_GREY_1,None),
	#'3': 'Buscar (por id)', #Consigna
#/



#___Sprites___ __________________________________________________
#Modulo: 'm_funciones_graficosH.py' (noEnUso)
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