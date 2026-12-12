#___Inclusiones___ __________________________________________________
from m_color import *                   #Color. Antes de 'm_configuracion.py'
from m_configuracion import *           #Parametros iniciales, Constantes globales, etc. ()



#___Vista___ __________________________________________________

def func_header():
	texto = 'Alumno: Hernán Biglieri | 2026 2do cuatrimestre | v2026-12-11d'
	#•Opcion (a)
		#width = len(texto)
		#cuadro = (
		#	f'┌{'─'*(width+2)}┐\n'
		#	f'│ {texto} |\n'
		#	f'└{'─'*(width+2)}┘'
		#)
		#f'| {'Alumno: Hernán Biglieri | 2026 2do cuatrimestre':<{width-4}} |\n'
		#print(func_color_rgb(cuadro,COLOR_RGB_GREY_1,None))
	#•Opcion (b)
	textoColor = (
		COLOR_PREFIJO +		 COLOR_RGB_PREFIJO				+ COLOR_RGB_BLACK_1 + COLOR_SUFIJO + 
		COLOR_PREFIJO +			COLOR_RGB_FONDO_PREFIJO	+ COLOR_RGB_CIAN_3	+ COLOR_SUFIJO + 
		' ' + texto + ' ' + COLOR_RESET
	)
	print(textoColor)
#}

def func_imprimeTituloOpcionActual( k ):
	'''
	k: menu key; v: menu value
	'''
	v = menu.get(k)
	print('\n'+'______________________________\n'+'Opción \''+func_color_rgb(k+'. '+v,None,1)+'\'')
	#print('______________________________\n'+'Opción \''+func_color_rgb(k+'. '+v,None,1)+'\'')
	print()
#}

def func_imprimeMenu( menu ):
	width = ancho_pantalla #global
	print('_'*width + '\n' + func_color_rgb('Opciones:',None,1))
	for k, v in menu.items():
		print(k+'. '+v,end='\n')
	#}
	print('¯'*width)
	#_
#}



#___Tablas___ __________________________________________________

def func_imprime_grillaRegistros_header( registro_headers ):
	'''
	[Función Interna] ejecutada por 'func_imprime_grillaRegistros()', no para ejecución directa.
	(global) grilla_acho_columnas: tiene diccionario con pares nombreCampo:ancho
	'''
	#f"{'id':<2} | {'Nombre':<{tablaAnchoCol_gd}} | {'Categoría':<{tablaAnchoCol_md}} | {'Precio ($)':<{tablaAnchoCol_ch}}"+
	texto_lista = []
	for campo_header in registro_headers:
		textoAAgregar = campo_header
		#Chequea si hay anchos definidos para columnas con ese nombre
		if campo_header in grilla_acho_columnas: #busca por defecto en keys, que es lo que se necesita.
			textoAAgregar = f'{campo_header:<{grilla_acho_columnas[campo_header]}}'
		#}
		#/
		texto_lista.append( textoAAgregar )
	#}
	texto_str = "| "+(" | ".join(texto_lista))+" |"
	texto_str += '\n'+('-'*len(texto_str))
	#
	print(func_color_rgb(texto_str,COLOR_RGB_CIAN_2,None))
#}

def func_imprime_grillaRegistros_unRegistro( registro_headers, registro ):
	'''
	[Función Interna] ejecutada por 'func_imprime_grillaRegistros()', no para ejecución directa.
	(global) grilla_acho_columnas: tiene diccionario con pares nombreCampo:ancho
	'''
	texto_lista = []
	#Combina cada campo de registro_headers con su correspondiente registro, para tener referencia de key y poder tomar anchos seteados para cada columna.
	#[Muestra]print('registro_headers: '+str(registro_headers))
	#[Muestra]print('registro: '+str(registro))
	diccionario_keyColumna_valor = dict(zip(registro_headers, registro))
	#[Muestra]print('diccionario_keyColumna_valor: '+str(diccionario_keyColumna_valor))
	#/
	for key, value in diccionario_keyColumna_valor.items():
		textoAAgregar = f'{value}' #pasa a Type: String
		#Chequea si hay anchos definidos para columnas con ese nombre
		if key in grilla_acho_columnas: #busca por defecto en keys, que es lo que se necesita.
			textoAAgregar = f'{value:<{grilla_acho_columnas[key]}}'
		#}
		#/
		texto_lista.append( textoAAgregar )
		#[Muestra] print('textoAAgregar: '+str(textoAAgregar)+ ' type: '+str(type(textoAAgregar)))
	#}
	#[Muestra] print([(x, type(x)) for x in texto_lista])
	texto_str = "| "+(" | ".join(texto_lista))+" |"
	#
	print(func_color_rgb(texto_str,COLOR_RGB_CIAN_2,None))
#}

def func_imprime_grillaRegistros( registrosResultado, tituloSobreGrilla='' ):
	'''
	registrosResultado: Lista de Diccionarios (campo:valor)(c/u por un registro obtenido de consulta). [{id:1,nombre:'robert'},{id:2,nombre:'gladis'},…]
	'''
	#if len( registros ) <= 0: #ya se validó fuera
	#	print(func_color_rgb(str_mensaje_ErrorListaSinProductos, COLOR_RGB_YELLOW_1, None))
	if tituloSobreGrilla: print(tituloSobreGrilla)
	#•Headers 1 vez: lo toma de 1er registro
	registro_header = registrosResultado[0].keys()
	func_imprime_grillaRegistros_header( registro_header )
	#•Valores
	for registroDiccionariosParKeyHeaderValue in registrosResultado:
		func_imprime_grillaRegistros_unRegistro( registro_header, registroDiccionariosParKeyHeaderValue.values() )
		#keys, es el mismo para todos los registros asi que uso registro_header ya tomado de registro 0; pero podría tomarlo tambien de cada registro con	registroDiccionariosParKeyHeaderValue.keys().
	#}
#}

#[Antigua]
#def func_imprime_grillaRegistros( registro_headers, registros, tituloSobreGrilla ):
#	'''
#	'''
#	#if len( registros ) <= 0: #ya se validó fuera
#	#	print(func_color_rgb(str_mensaje_ErrorListaSinProductos, COLOR_RGB_YELLOW_1, None))
#	print(tituloSobreGrilla)
#	func_imprime_grillaRegistros_header( registro_headers )
#	for registro in registros:
#		func_imprime_grillaRegistros_unRegistro( registro_headers, registro )
#	#}
##}
