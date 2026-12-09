#___Inclusiones___ __________________________________________________
from m_color import *                   #Color. Antes de 'm_configuracion.py'
from m_configuracion import *           #Parametros iniciales, Constantes globales, etc. ()



#___Vista___ __________________________________________________

def func_header():
	texto = 'Alumno: Hernán Biglieri | 2026 2do cuatrimestre | v2026-12-08a'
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
	'''(global) grilla_acho_columnas: tiene diccionario con pares nombreCampo:ancho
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
	'''(global) grilla_acho_columnas: tiene diccionario con pares nombreCampo:ancho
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

def func_imprime_grillaRegistros( registro_headers, registros, tituloSobreGrilla ):
	#if len( registros ) <= 0: #ya se validó fuera
	#	print(func_color_rgb(str_mensaje_ErrorListaSinProductos, COLOR_RGB_YELLOW_1, None))
	print(tituloSobreGrilla)
	func_imprime_grillaRegistros_header( registro_headers )
	for registro in registros:
		func_imprime_grillaRegistros_unRegistro( registro_headers, registro )
	#}
#}

#def func_busqueda_imprime_tablaProductos_header():
#	texto = (
#		func_color_rgb('(↓ or: posición original)',COLOR_RGB_GREY_1,None)+'\n'+
#		f"{'or':<2} | {'Nombre':<{tablaAnchoCol_gd}} | {'Categoría':<{tablaAnchoCol_md}} | {'Precio ($)':<{tablaAnchoCol_ch}}"
#		'\n'+
#		'-'*(2+(3*3)+(1*tablaAnchoCol_gd)+(1*tablaAnchoCol_md)+(1*tablaAnchoCol_ch))
#	)
#	print(func_color_rgb(texto,COLOR_RGB_CIAN_2,None),end='')
#	print()
##}

#def func_busqueda_imprime_tablaProductos_unRegistro(p):
#	posicionEnOriginal =  p[0] + 1 #i: indiceEnQueGenero → n: i+1 para que muestre iniciando desde 1.
#	texto = f'{posicionEnOriginal:>2} | {p[1]:<{tablaAnchoCol_gd}} | {p[2]:<{tablaAnchoCol_md}} | {p[3]:>{tablaAnchoCol_ch}}'
#	print(func_color_rgb(texto,COLOR_RGB_CIAN_2,None))
##}



