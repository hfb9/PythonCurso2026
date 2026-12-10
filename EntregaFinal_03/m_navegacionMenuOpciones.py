#___Inclusiones___ __________________________________________________
from m_color import *                   #Funciones Color. Antes de 'm_configuracion.py'.
from m_vista import *                   #Tablas, Cuadros contenedores de texto, etc.
from m_funciones_variasH import *       #Limpia pantalla, etc.
#[x]import m_funciones_graficosH            #Movimiento de cursor, Dibujo Ascii, etc.
from m_db import *                      #Conexion DB, etc.



#___Comunes___ __________________________________________________



#___Navegacion___ __________________________________________________

def opcionMenu_salir():
	func_imprimeTituloOpcionActual('0')
	print()
	if input('[?] ¿Seguro desea Salir del programa? ' + func_color_rgb('(se perderán los datos que no haya Guardado)',COLOR_RGB_GREY_1,None) + ' ' + func_color_rgb('(s/n)',COLOR_RGB_GREY_1,None) + ': ').strip().lower() == 's' :
		return True #flag_terminarEjecucion = True
	#}
	#↓«=»else:
	print(func_color_rgb(f'[x] Salir cancelado',COLOR_RGB_RED_2,None))
	func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAMenu)
#}


def opcionMenu_agregarProducto():
	func_limpiaPantalla()
	#___
	#┌W0_1
	#[x][antiguo]flag_va1nivelAtras = False
	#[x][antiguo]flag_va2nivelesAtras = False
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] flag_vaANivelRaiz = False
	while True: #[~] 'do while'
		#[#Anchor_W0_1]
		datosAInsertar = {}
		func_imprimeTituloOpcionActual('1') #'1. Agregar producto'
		#•Ingreso Nombre
		#┌W0_1_1
		flag_va1nivelAtras = False
		flag_va2nivelesAtras = False
		flag_vaANivelRaiz = False
		while True: #[~] 'do while'
			#[#Anchor_W0_1_1]
			flag_ComandoNavegacion, datosAInsertar[KEY_NOMBRE] = func_ingresoYValidacion( grilla_campos_tipo[KEY_NOMBRE], 'Nombre del Producto', str_comentario_vacio_paraAtrasOMenu ) #recibe Lista con 2 elementos.
			#'[Enter](vacío) o "-0": para volver Atrás/Menú'
			if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0]' (nivel raiz (Menú)) (2 niveles atrás)
				flag_va2nivelesAtras = True
				break
			elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
				flag_vaANivelRaiz = True
				break				
			#}
			#•Chequea string que comienza con '-' para 'Comandos de navegacíon de menu'.
			elif flag_ComandoNavegacion == -1:
				#aca no se espera 'Comandos de navegacíon de menu'
				print(func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ')
				print( str_mensaje_ErrorIngresoAlfanumerico )
				continue #Error y vuelve a pedir Nombre.
			#}
			#si todas los validaciones previas ok: acepta ingreso y sigue adelante
			#_
			#•Valida que el registro no exista (Búsqueda exacta)
			#««[ proceso ]»»
			#→[Hacer]print('*!Aca chequea si ya existe')
			#if func_busqueda_siExacto_caseInsensitive( datosAInsertar[KEY_NOMBRE], Productos ):
			#	print(func_color_rgb('[!] No permitido:', COLOR_RGB_RED_1, BOLD)+' Ese producto ya figura en la lista.')
			#	print('Vuelva a intentar')
			#	continue #Repite pedido de misma Variable.
			#else:
			#si todas los validaciones previas ok: acepta ingreso y sigue adelante
			break #sigue adelante
		#}/while
		if flag_va1nivelAtras: continue
		if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
		if flag_vaANivelRaiz: break
		#└/W0_1_1
		#
		#•Ingreso Categoría
		flag_ComandoNavegacion, datosAInsertar[KEY_CATEGORIA] = func_ingresoYValidacion( grilla_campos_tipo[KEY_CATEGORIA], 'Categoría del Producto', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
		#'[Enter](vacío) para volver Atrás, "-0": para volver Menú'.
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
			func_limpiaPantalla()
			continue
		elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
			flag_vaANivelRaiz = True
			break
		#}
		#•Ingreso Descripción
		flag_ComandoNavegacion, datosAInsertar[KEY_DESCRIPCION] = func_ingresoYValidacion( grilla_campos_tipo[KEY_DESCRIPCION], 'Descripción del Producto', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
		#'[Enter](vacío) para volver Atrás, "-0": para volver Menú'.
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
			func_limpiaPantalla()
			continue
		elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
			flag_vaANivelRaiz = True
			break
		#}
		#•Ingreso Descripción
		flag_ComandoNavegacion, datosAInsertar[KEY_CANTIDAD] = func_ingresoYValidacion( grilla_campos_tipo[KEY_CANTIDAD], 'Cantidad', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
		#'[Enter](vacío) para volver Atrás, "-0": para volver Menú'.
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
			func_limpiaPantalla()
			continue
		elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
			flag_vaANivelRaiz = True
			break
		#}
		#•Ingreso Precio
		flag_ComandoNavegacion, datosAInsertar[KEY_PRECIO] = func_ingresoYValidacion( grilla_campos_tipo[KEY_PRECIO], 'Precio del Producto (con \'.\')', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
			func_limpiaPantalla()
			continue 
		elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
			flag_vaANivelRaiz = True
			break
		#}
		#_
		#•Si no hay errores, procesa los campos ingresados.
		#««[ proceso ]»»
		datosAInsertar[KEY_NOMBRE] = datosAInsertar[KEY_NOMBRE].capitalize()
		datosAInsertar[KEY_CATEGORIA] = datosAInsertar[KEY_CATEGORIA].capitalize()
		#Agrega a DB
		dbProceso_alta(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,datosAInsertar) #mensajes de ok/error, dentro de la función.
		#↑Muestra la misma función de db…()
		#[hacer]func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
	#}/while
	#[x][antiguo]if flag_va1nivelAtras: continue
	#[x][antiguo]if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] if flag_vaANivelRaiz: break
	#└/W0_1
#}


def opcionMenu_listarProductos():
	func_limpiaPantalla()
	func_imprimeTituloOpcionActual('2') #'2': 'Mostrar productos'
	dbProceso_muestra_completa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE)
	func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAMenu)
#}


def opcionMenu_buscarPorNombre():
	func_limpiaPantalla()
	#Podria verificar que no estuviera vacía.
	#___
	#┌W0_3
	#[x][antiguo]flag_va1nivelAtras = False
	#[x][antiguo]flag_va2nivelesAtras = False
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] flag_vaANivelRaiz = False
	while True: #[~] 'do while'
		#[#Anchor_W0_3]	
		func_imprimeTituloOpcionActual('3') #'3': 'Buscar (por Nombre)',
		datosABuscar = '' #nombre
		#•Ingreso Nombre
		#sin while?
		#[#Anchor_W0_1_1]
		flag_ComandoNavegacion, datosABuscar = func_ingresoYValidacion( grilla_campos_tipo[KEY_NOMBRE], 'Nombre del Producto', str_comentario_vacio_paraAtrasOMenu ) #recibe Lista con 2 elementos.
		#'[Enter](vacío) o "-0": para volver Atrás/Menú'
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0]' (nivel raiz (Menú)) (2 niveles atrás)
			flag_va2nivelesAtras = True
			break
		elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
			flag_vaANivelRaiz = True
			break				
		#}
		#•Chequea string que comienza con '-' para 'Comandos de navegacíon de menu' (srings que fueron ingresados como '-algo', se procesan devolviendo flag_ComandoNavegacion = -1, para avisar que se debe evaluar fuera, y el string lo devuelve sih '-'.
		elif flag_ComandoNavegacion == -1:
			#aca no se espera 'Comandos de navegacíon de menu'
			print(func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ')
			print( str_mensaje_ErrorIngresoAlfanumerico )
			continue #Error y vuelve a pedir Nombre.
		#}
		#si todas los validaciones previas ok: acepta ingreso y sigue adelante
		#_
		#•Si no hay errores, aplica la búsqueda.
		#««[ proceso ]»»
		#(opcional visualizacion)
		func_limpiaPantalla()
		func_imprimeTituloOpcionActual('3') #'3': 'Buscar (por Nombre)',
		#/
		#
		print('\n'+'» Lista de Resultados:')
		print( func_color_rgb('Término de Búsqueda: "',COLOR_RGB_GREY_1,None) + func_color_rgb(datosABuscar,COLOR_RGB_ORANGE_2,BOLD) + func_color_rgb('"',COLOR_RGB_GREY_1,None) )
		#•Opcion A) Búsqueda Exacta
		dbProceso_busqueda_exacta(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar)
		#↑Muestra la misma función de db…()
		#•Opcion B) Búsqueda Laxa
		dbProceso_busqueda_laxa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar) #resultadoBusqueda_bool = dbProceso_busqueda_laxa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar)
		#↑Muestra la misma función de db…() / Devuelve True si hay coincidencias, False si no.
	#}
	#[x][antiguo]if flag_va1nivelAtras: continue
	#[x][antiguo]if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] if flag_vaANivelRaiz: break
	#└/W0_3	
	#}
#}


def opcionMenu_eliminar():
	#[x][antiguo]#┌W0_4
	#[x][antiguo]flag_va1nivelAtras = False
	#[x][antiguo]flag_va2nivelesAtras = False
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] flag_vaANivelRaiz = False
	while True: #[~] 'do while'
		#[#Anchor_W0_4]
		func_limpiaPantalla()
		#┌W0_4_1
		flag_va1nivelAtras = False
		flag_va2nivelesAtras = False
		flag_vaANivelRaiz = False
		while True: #[~] 'do while'
			#[#Anchor_W0_4_1]
			func_imprimeTituloOpcionActual('4') #'4': 'Eliminar producto'
			datosABuscar = '' #nombre
			#•Pide Nombre a Buscar para acotar preselección (o -list para ver registros y sus ids)
			flag_list_mostrarListaCompleta = False
			flag_ComandoNavegacion, datosABuscar = func_ingresoYValidacion( grilla_campos_tipo[KEY_NOMBRE], 'Nombre del Producto (para pre-ver lista parcial)', str_comentario_vacio_paraAtrasOMenu + str_comentario_separador + str_comentario_guionlist_paraPreverLista )
			if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_4]' (2 niveles atrás)
				flag_va2nivelesAtras = True
				break
			elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
				#Repite pedido de ingreso nombre producto.
				flag_vaANivelRaiz = True
				break
			#•Chequea string que comienza con '-' para 'Comandos de navegacíon de menu' (srings que fueron ingresados como '-algo', se procesan devolviendo flag_ComandoNavegacion = -1, para avisar que se debe evaluar fuera, y el string lo devuelve sih '-'.
			elif flag_ComandoNavegacion == -1:
				if datosABuscar == 'list': #funcion validadora 'func_ingresoYValidacion()' recibe '-list' devuelve aviso en parametro de flag con valor -1, y limpia el '-' del string devolviendo este limpio en el parámetro de texto. ([Ej] si se ingresa de entrada 'list' sin '-', no interpreta este flag y lo pasa de como string normal saltando este bloque).
					flag_list_mostrarListaCompleta = True
					#[x][Antiguo] continue #muestra Lista y vuelve a pedir Nombre.
					break #sigue, mostrara lista y pasará a pedir id
				#}
				#Si se paso algún '-algo' y no figura aquí para evaluar, emite error porque no es un comando esperado.
				print(func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ')
				print( str_mensaje_ErrorIngresoAlfanumerico )
				continue #Error y vuelve a pedir Nombre.
			#}
			#Si todas los validaciones previas ok: acepta ingreso y sigue adelante.
			#««[ proceso ]»»
			break
		#}
		if flag_va1nivelAtras: continue
		if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
		if flag_vaANivelRaiz: break
		#└W0_4_1
		#_
		#•Búsqueda Laxa:
		#print('\n'+'» Lista de Resultados ('+func_color_rgb('Candidatos a Eliminar',None,BOLD)+'):')
		#┌W0_4_2
		flag_va1nivelAtras = False
		flag_va2nivelesAtras = False
		flag_vaANivelRaiz = False
		while True: #[~] 'do while'
			#[#Anchor_W0_4_2]
			if flag_list_mostrarListaCompleta: #ingresó '-list' y muestra todos los productos
				resultadoLista_bool = dbProceso_muestra_completa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE)
				if not resultadoLista_bool:
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					flag_vaANivelRaiz = True
					break
				#}
				#else: sigue y pide id
			else: #ingresó nombre y muestra coincidencias
				#•Muestra Registros coincidentes con el Nombre ingresado:
				print('\n'+'» Candidatos a Eliminar. ',end='')
				print( f'Productos coincidentes con: "'+func_color_rgb(datosABuscar,COLOR_RGB_ORANGE_2,BOLD)+'"')
				resultadoLista_bool = dbProceso_busqueda_laxa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar)
				#↑Muestra la misma función de db…() / Devuelve True si hay coincidencias, False si no.
				if not resultadoLista_bool:
					#•Muestra no hay resultados:
					#↑Muestra la misma función de db…() #print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan con \033[1m"{datosABuscar}"\033[0m',COLOR_RGB_RED_2,None))
					#input('\n'+ func_color_rgb(str_mensaje_detieneHastaEnterVaAProseguir,COLOR_RGB_GREY_1,None))
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					flag_va1nivelAtras = True
					break
				#else (true) #sigue y pide id
				#}
			#}
			#_			
			
			#•Hay posibles Eliminables:	#if len(ResultadosDeBusqueda_laxa_paraEliminar) > 0:
			#•Pide Nro para Elegir cual de los Candidatos encontrados Eliminar:
			#┌W0_4_2_1
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				#[#Anchor_W0_4_2_1]
				print(f'\nConfirme el Registro a Eliminar indicando su \'{KEY_ID}\':')
				flag_ComandoNavegacion, idAEliminar = func_ingresoYValidacion( grilla_campos_tipo[KEY_ID], KEY_ID, str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
				if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_4]' (2 niveles atrás)
					#Directo retrocede 2 niveles - Porque aquí no sirve ir atrás solo 1 nivel porque allí Repite impresion de Lista y Solicitud de Nro de orden (registro) a eliminar.
					flag_va2nivelesAtras = True
					break
				elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
					#Repite pedido de ingreso nombre producto.
					flag_vaANivelRaiz = True
					break
				#}
				#««[ proceso ]»»
				#•Valida si el registro existe entre los devueltos
				#{ idAAfectar
				#[Antiguo]
				#lista_indice_cadaRegistro = [ int(n[0]) for n in ResultadosDeBusqueda_laxa_paraEliminar ] #Arma Lista con el 1er campo de cada registro de la busqueda, osea, con los nros de orden de los registros coincidentes. se usaran para validar si al elegir uno figura o se eligió uno que no corresponde.
				#indice_aAfectar = int(nroOrden) - 1
				#if indice_aAfectar not in lista_indice_cadaRegistro: #ambas int
				#	print(func_color_rgb('[!]', COLOR_RGB_RED_1, BOLD)+' Ese número de registro no corresponde con los pre-seleccionados.')
				#	print('Vuelva a intentar')
				#	continue #Repite Solicitud de Nro de orden (registro) a afectar.
				##else:
				break #Sigue adelante.
				#}
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			if flag_vaANivelRaiz: break
			#}
			#└W0_4_2_1
			#_
			#•Elimina:
			resultadoEliminacion_bool, diccionarioRegistroEliminado = dbProceso_elimina_porId( DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,idAEliminar ) #diccionarioRegistroEliminado es registro o bien {} si no tuvo exito.
			#↑Muestra la misma función de db…() / Devuelve True si hay coincidencias, False si no.
			if resultadoEliminacion_bool:
				func_limpiaPantalla()
				func_imprimeTituloOpcionActual('4') #'4': 'Eliminar producto'
				#[x][Muestra]print('registroBorrado_valores: '+str(diccionarioRegistroEliminado.keys()))
				#[x][Muestra]print('registroBorrado_headers: '+str(diccionarioRegistroEliminado.values())) #registroBorrado_registrosDeValores { (registro 1) }
				print(f"\n» {func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Baja exitosa.")
				func_imprime_grillaRegistros( diccionarioRegistroEliminado.keys(), [diccionarioRegistroEliminado.values()], '» Producto eliminado:' ) #[diccionarioRegistroEliminado.values()] es lista con 1 registro por 1 resultado
				#print('\n'+'Lista actualizada:')
				#Muestra Tabla
				func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAMenu)
				#dbProceso_muestra_completa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE)
				flag_va1nivelAtras = True
				break
			else:
				print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo Eliminar el Producto.')
				func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
				str_mensaje_detieneHastaEnterVaAProseguir
				flag_va1nivelAtras = True
				break
			#}
		#}
		if flag_va1nivelAtras: continue
		if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
		if flag_vaANivelRaiz: break
		#└W0_4_2
	#}
	#[x][antiguo]if flag_va1nivelAtras: continue
	#[x][antiguo]if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] if flag_vaANivelRaiz: break
	#[x][antiguo]#└/W0_4
#}


def opcionMenu_actualizar():
	#[x][antiguo]#┌W0_5
	#[x][antiguo]flag_va1nivelAtras = False
	#[x][antiguo]flag_va2nivelesAtras = False
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] flag_vaANivelRaiz = False
	while True: #[~] 'do while'
		#[#Anchor_W0_5]
		func_limpiaPantalla()
		#┌W0_5_1
		flag_va1nivelAtras = False
		flag_va2nivelesAtras = False
		flag_vaANivelRaiz = False
		while True: #[~] 'do while'
			#[#Anchor_W0_5_1]
			func_imprimeTituloOpcionActual('5') #'5': 'Actualizar producto'
			datosABuscar = '' #nombre
			#•Pide Nombre a Buscar para acotar preselección (o -list para ver registros y sus ids)
			flag_list_mostrarListaCompleta = False
			flag_ComandoNavegacion, datosABuscar = func_ingresoYValidacion( grilla_campos_tipo[KEY_NOMBRE], 'Nombre del Producto (para pre-ver lista parcial)', str_comentario_vacio_paraAtrasOMenu + str_comentario_separador + str_comentario_guionlist_paraPreverLista )
			if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_5]' (2 niveles atrás)
				flag_va2nivelesAtras = True
				break
			elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
				#Repite pedido de ingreso nombre producto.
				flag_vaANivelRaiz = True
				break
			#•Chequea string que comienza con '-' para 'Comandos de navegacíon de menu' (srings que fueron ingresados como '-algo', se procesan devolviendo flag_ComandoNavegacion = -1, para avisar que se debe evaluar fuera, y el string lo devuelve sih '-'.
			elif flag_ComandoNavegacion == -1:
				if datosABuscar == 'list': #funcion validadora 'func_ingresoYValidacion()' recibe '-list' devuelve aviso en parametro de flag con valor -1, y limpia el '-' del string devolviendo este limpio en el parámetro de texto. ([Ej] si se ingresa de entrada 'list' sin '-', no interpreta este flag y lo pasa de como string normal saltando este bloque).
					flag_list_mostrarListaCompleta = True
					#[x][Antiguo] continue #muestra Lista y vuelve a pedir Nombre.
					break #sigue, mostrara lista y pasará a pedir id
				#}
				#Si se paso algún '-algo' y no figura aquí para evaluar, emite error porque no es un comando esperado.
				print(func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ')
				print( str_mensaje_ErrorIngresoAlfanumerico )
				continue #Error y vuelve a pedir Nombre.
			#}
			#Si todas los validaciones previas ok: acepta ingreso y sigue adelante.
			#««[ proceso ]»»
			break
		#}
		if flag_va1nivelAtras: continue
		if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
		if flag_vaANivelRaiz: break
		#└W0_5_1
		#_
		#•Búsqueda Laxa:
		#print('\n'+'» Lista de Resultados ('+func_color_rgb('Candidatos a Eliminar',None,BOLD)+'):')		
		#┌W0_5_2
		flag_va1nivelAtras = False
		flag_va2nivelesAtras = False
		flag_vaANivelRaiz = False
		while True: #[~] 'do while'
			func_limpiaPantalla()
			#[#Anchor_W0_5_2]
			if flag_list_mostrarListaCompleta: #ingresó '-list' y muestra todos los productos
				resultadoLista_bool = dbProceso_muestra_completa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE)
				if not resultadoLista_bool:
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					flag_vaANivelRaiz = True
					break
				#}
				#else: sigue y pide id
			else: #ingresó nombre y muestra coincidencias
				#•Muestra Registros coincidentes con el Nombre ingresado:
				print('\n'+'» Candidatos a Modificar. ',end='')
				print( f'Productos coincidentes con: "'+func_color_rgb(datosABuscar,COLOR_RGB_ORANGE_2,BOLD)+'"')
				resultadoLista_bool = dbProceso_busqueda_laxa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar)
				#↑Muestra la misma función de db…() / Devuelve True si hay coincidencias, False si no.
				if not resultadoLista_bool:
					#•Muestra no hay resultados:
					#↑Muestra la misma función de db…() #print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan con \033[1m"{datosABuscar}"\033[0m',COLOR_RGB_RED_2,None))
					#input('\n'+ func_color_rgb(str_mensaje_detieneHastaEnterVaAProseguir,COLOR_RGB_GREY_1,None))
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					flag_va1nivelAtras = True
					break
				#else (true) #sigue y pide id
				#}
			#}
			#_			
			
			#•Hay posibles Modificables:	#if len(ResultadosDeBusqueda_laxa_paraEliminar) > 0:
			#•Pide id para Elegir cual de los Candidatos encontrados Modificar:
			#┌W0_5_2_1
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				#[#Anchor_W0_5_2_1]
				print(f'\nConfirme el Registro a Modificar indicando su \'{KEY_ID}\':')
				flag_ComandoNavegacion, idAEliminar = func_ingresoYValidacion( grilla_campos_tipo[KEY_ID], KEY_ID, str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
				if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_5]' (2 niveles atrás)
					#Directo retrocede 2 niveles - Porque aquí no sirve ir atrás solo 1 nivel porque allí Repite impresion de Lista y Solicitud de Nro de orden (registro) a eliminar.
					flag_va2nivelesAtras = True
					break					
				elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
					#Repite pedido de ingreso nombre producto.
					flag_vaANivelRaiz = True
					break
				#}
				#««[ proceso ]»»
				#•Valida si el registro existe entre los devueltos
				#{ idAAfectar
				#[Antiguo]
				#lista_indice_cadaRegistro = [ int(n[0]) for n in ResultadosDeBusqueda_laxa_paraEliminar ] #Arma Lista con el 1er campo de cada registro de la busqueda, osea, con los nros de orden de los registros coincidentes. se usaran para validar si al elegir uno figura o se eligió uno que no corresponde.
				#indice_aAfectar = int(nroOrden) - 1
				#if indice_aAfectar not in lista_indice_cadaRegistro: #ambas int
				#	print(func_color_rgb('[!]', COLOR_RGB_RED_1, BOLD)+' Ese número de registro no corresponde con los pre-seleccionados.')
				#	print('Vuelva a intentar')
				#	continue #Repite Solicitud de Nro de orden (registro) a afectar.
				##else:
				break #Sigue adelante.
				#}
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			if flag_vaANivelRaiz: break
			#}
			#└W0_5_2_1
			#_
			#•Pide campos a modificar:
			#┌W0_5_2_2
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				#[#Anchor_W0_5_2_2]
				print(f'\n¿Que campo va a Modificar?:')
				for opc, (campo_nombre, campo_tipo) in enumerate(grilla_campos_tipo.items(), start=1):
					#print(f'{func_color_rgb(f"{opc}.",COLOR_RGB_YELLOW_1,BOLD)} {campo_nombre}')
					if campo_nombre != KEY_ID: #Saltea id ya que no debe ser modificable.
						print(f'{func_color_rgb(str(opc)+".",COLOR_RGB_YELLOW_1,BOLD)} {campo_nombre}')
					else:
						print(f'{func_color_rgb(str(opc)+".",COLOR_RGB_GREY_1,BOLD)} {func_color_rgb(campo_nombre +' (no permitido)',COLOR_RGB_GREY_1,NORMAL)}')
				#}
				flag_ComandoNavegacion, opcionCampoAModificar = func_ingresoYValidacion( 'int', 'Opc. n°', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
				if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_5]' (2 niveles atrás)
					#Directo retrocede 2 niveles - Porque aquí no sirve ir atrás solo 1 nivel porque allí Repite impresion de Lista y Solicitud de Nro de orden (registro) a eliminar.
					#flag_va2nivelesAtras = True
					flag_va1nivelAtras = True #vuelve a pedir id
					break
				elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
					#Repite pedido de ingreso nombre producto.
					flag_vaANivelRaiz = True
					break
				#}
				#•Verifica si opción ingresada es valida:
				flag_opcionCampoAModificar_valida = False
				for opc, (campo_nombre, campo_tipo) in enumerate(grilla_campos_tipo.items(), start=1):
					#[x][Muestra]print('opcionCampoAModificar: '+str(opcionCampoAModificar)+ ' t: '+str(type(opcionCampoAModificar)))
					#[x][Muestra]print('opc: '+str(opc)+ ' t: '+str(type(opc)))
					if str(opcionCampoAModificar) == str(opc) and campo_nombre != KEY_ID: #Saltea id ya que no debe ser modificable.
						opcionCampoAModificar_campoTipo = campo_tipo
						opcionCampoAModificar_campoNombre = campo_nombre
						flag_opcionCampoAModificar_valida = True
					#}
				#}
				if not flag_opcionCampoAModificar_valida: #invalida
					print(func_color_rgb('[!]', COLOR_RGB_RED_1, BOLD)+' La opción \''+ str(opcionCampoAModificar) +'\' no es válida.')	
					print('Vuelva a intentar')
					continue #Repite Solicitud de Campo a Modificar
				#}
				#else:
				break #Sigue adelante.
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			if flag_vaANivelRaiz: break
			#}
			#└W0_5_2_2
			

			#•Pide valor a insertar:
			#┌W0_5_2_3
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				#[#Anchor_W0_5_2_3]
				#[x]print(f'\nInserte el nuevo valor:')
				#Según tipo de dato del campo elegido:
				#Usa:
				#	·opcionCampoAModificar_campoTipo: para validar int,real,alphanum.
				# ·opcionCampoAModificar_campoNombre: nombre campo db para UPDATE.
				# ·datosAInsertar: valor a insertar
				flag_ComandoNavegacion, datosAInsertar = func_ingresoYValidacion( opcionCampoAModificar_campoTipo, 'Nuevo valor para \''+opcionCampoAModificar_campoNombre+'\'', str_comentario_vacio_paraAtrasOMenu ) #recibe Lista con 2 elementos.
				if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_5]' (2 niveles atrás)
					#Directo retrocede 2 niveles - Porque aquí no sirve ir atrás solo 1 nivel porque allí Repite impresion de Lista y Solicitud de Nro de orden (registro) a eliminar.
					#flag_va2nivelesAtras = True
					flag_va1nivelAtras = True #[!] no esta anidado asi que vuelve a pedir id de registro, no campo a modificar
					break
				elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
					#Repite pedido de ingreso nombre producto.
					flag_vaANivelRaiz = True
					break
				#}
				#•Chequea string que comienza con '-' para 'Comandos de navegacíon de menu'.
				#elif flag_ComandoNavegacion == -1:
				#	#aca no se espera 'Comandos de navegacíon de menu'
				#	print(func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ')
				#	print( str_mensaje_ErrorIngresoAlfanumerico )
				#	continue #Error y vuelve a pedir Nombre.
				##}
				##si todas los validaciones previas ok: acepta ingreso y sigue adelante
				break #Sigue adelante.
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			if flag_vaANivelRaiz: break
			#}
			#└W0_5_2_3

			##•Modifica:
			#[Muestra]print ( f'modificará: Campo DB: {opcionCampoAModificar_campoNombre} (tipo: {opcionCampoAModificar_campoTipo}) | Dato: {datosAInsertar}')
			resultadoEliminacion_bool, diccionarioRegistroModificado = dbProceso_modifica( DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,opcionCampoAModificar_campoNombre,datosAInsertar,idAEliminar )
			#↑Muestra la misma función de db…() / Devuelve True si hay coincidencias, False si no.
			if resultadoEliminacion_bool:
				func_limpiaPantalla()
				func_imprimeTituloOpcionActual('5') #'5': 'Actualizar producto'
				print(f"\n» {func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Se modificó:")
				func_imprime_grillaRegistros( diccionarioRegistroModificado.keys(), [diccionarioRegistroModificado.values()], '» Producto modificado:' ) #[diccionarioRegistroModificado.values()] es lista con 1 registro por 1 resultado
				#print('\n'+'Lista actualizada:')
				#Muestra Tabla
				func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAMenu)
				#dbProceso_muestra_completa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE)
				flag_va1nivelAtras = True
				break
			else:
				print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo Modificar el Producto.')
				func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
				str_mensaje_detieneHastaEnterVaAProseguir
				flag_va1nivelAtras = True
				break
			##}
		#}
		if flag_va1nivelAtras: continue
		if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
		if flag_vaANivelRaiz: break
		#└W0_5_2
	#}
	#[x][antiguo]if flag_va1nivelAtras: continue
	#[x][antiguo]if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] if flag_vaANivelRaiz: break
	#[x][antiguo]#└/W0_5
#}
