#___Inclusiones___ __________________________________________________
from m_color import *                   #Funciones Color. Antes de 'm_configuracion.py'.
from m_vista import *                   #Tablas, Cuadros contenedores de texto, etc.
from m_funciones_variasH import *       #Limpia pantalla, etc.
#[x]import m_funciones_graficosH            #Movimiento de cursor, Dibujo Ascii, etc.
from m_db import *                      #Conexion DB, etc.
#[x]import copy                             #Para copia de Lista de Diccionarios (copia, no referencia)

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
			#[Notas] while para admitir 'Comandos de navegacíon de menu' (mediante flag_ComandoNavegacion == -1:). si no se usa, al pasar -algo, no estando 'algo' entre los comandos aca definidos, lo admitiría como 'algo' y no daría advertencia.
			#[#Anchor_W0_1_1]
			flag_ComandoNavegacion, datosAInsertar[KEY_NOMBRE] = func_ingresoYValidacion( grilla_campos_tipo[KEY_NOMBRE], 'Nombre del Producto', str_comentario_vacio_paraAtrasOMenu ) #recibe Lista con 2 elementos.
			#'[Enter](vacío) o "-0": para volver Atrás/Menú'
			if flag_ComandoNavegacion == 1: #va a Nivel raiz (sale a Menú) (2 niveles atrás)
				flag_va2nivelesAtras = True
				break
			elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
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
			#««[ proceso ]»»
			#•Valida que el registro no exista (Búsqueda exacta)
			resultadoBusqueda_nombreNoRepetido_bool, registrosResultado_nombreNoRepetido = dbProceso_busqueda_exacta(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosAInsertar[KEY_NOMBRE], True) #Ultimo parámetro opcional modoSilencioso=True para que solo devuelva y no imprima nada.
			if resultadoBusqueda_nombreNoRepetido_bool:
				print()
				print(func_color_rgb('[!] ', COLOR_RGB_ORANGE_1, BOLD)+'Proceso detenido.')
				func_imprime_grillaRegistros( registrosResultado_nombreNoRepetido, '» Ya existía este registro con campo "'+func_color_rgb(KEY_NOMBRE, COLOR_RGB_CIAN_1, BOLD)+'" valor "'+func_color_rgb(datosAInsertar[KEY_NOMBRE],COLOR_RGB_ORANGE_2,BOLD)+'"' )
				print()
				continue #Error y vuelve a pedir Nombre.
			#}
			#_
			#si todas los validaciones previas ok: acepta ingreso y sigue adelante
			break #sigue adelante
		#}/while
		if flag_va1nivelAtras: continue
		if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
		if flag_vaANivelRaiz: break
		#└/W0_1_1
		#
		print()
		#•Ingreso Categoría
		flag_ComandoNavegacion, datosAInsertar[KEY_CATEGORIA] = func_ingresoYValidacion( grilla_campos_tipo[KEY_CATEGORIA], 'Categoría del Producto', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
		#'[Enter](vacío) para volver Atrás, "-0": para volver Menú'.
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
			func_limpiaPantalla()
			continue
		elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
			flag_vaANivelRaiz = True
			break
		#}
		print()
		#•Ingreso Descripción
		flag_ComandoNavegacion, datosAInsertar[KEY_DESCRIPCION] = func_ingresoYValidacion( grilla_campos_tipo[KEY_DESCRIPCION], 'Descripción del Producto', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
		#'[Enter](vacío) para volver Atrás, "-0": para volver Menú'.
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
			func_limpiaPantalla()
			continue
		elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
			flag_vaANivelRaiz = True
			break
		#}
		print()
		#•Ingreso Descripción
		flag_ComandoNavegacion, datosAInsertar[KEY_CANTIDAD] = func_ingresoYValidacion( grilla_campos_tipo[KEY_CANTIDAD], 'Cantidad', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
		#'[Enter](vacío) para volver Atrás, "-0": para volver Menú'.
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
			func_limpiaPantalla()
			continue
		elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
			flag_vaANivelRaiz = True
			break
		#}
		print()
		#•Ingreso Precio
		flag_ComandoNavegacion, datosAInsertar[KEY_PRECIO] = func_ingresoYValidacion( grilla_campos_tipo[KEY_PRECIO], 'Precio del Producto (con \'.\')', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
		if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
			func_limpiaPantalla()
			continue 
		elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
			flag_vaANivelRaiz = True
			break
		#}
		#_
		#•Si no hay errores, procesa los campos ingresados.
		#««[ proceso ]»»
		datosAInsertar[KEY_NOMBRE] = datosAInsertar[KEY_NOMBRE].capitalize()
		datosAInsertar[KEY_CATEGORIA] = datosAInsertar[KEY_CATEGORIA].capitalize()
		#Agrega a DB
		resultadoAlta_bool, diccionarioRegistroAgregado = dbProceso_alta(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,datosAInsertar) #mensajes de ok/error, dentro de la función.
		#↑La misma función de db…() Muestra

		if resultadoAlta_bool:
			func_limpiaPantalla()
			func_imprimeTituloOpcionActual('1') #'1. Agregar producto'
			print(f"{func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Alta exitosa.")
			#Muestra Campo agregado:
			func_imprime_grillaRegistros( diccionarioRegistroAgregado, '» Producto agregado:' ) #Lista con 0,1,o más Diccionarios (c/u 1 registro (por 1 resultado).
			#print()
			continue #conserva Id elegido, repite pedido de Campo a modificar y luego Valor
		else:
			print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo Agregar el Producto.')
			#func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
			continue
		#}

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
		if flag_ComandoNavegacion == 1: #va a Nivel raiz (sale a Menú) (2 niveles atrás)
			flag_va2nivelesAtras = True; break
		elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
			flag_vaANivelRaiz = True; break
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
		print('» Lista de Resultados:')
		print( f'{func_color_rgb('Término de Búsqueda: "',COLOR_RGB_GREY_1,None)}{func_color_rgb(datosABuscar,COLOR_RGB_ORANGE_2,BOLD)}{func_color_rgb('"',COLOR_RGB_GREY_1,None)}' )
		#•Opcion A) Búsqueda Exacta
		resultadoBusqueda_bool, registrosResultado = dbProceso_busqueda_exacta(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar)
		#↑La misma función de db…() Muestra
		#•Opcion B) Búsqueda Laxa
		resultadoBusqueda_bool, registrosResultado = dbProceso_busqueda_laxa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar)
		#↑La misma función de db…() Muestra / Devuelve True si hay coincidencias, False si no.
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
			flag_ComandoNavegacion, datosABuscar = func_ingresoYValidacion( grilla_campos_tipo[KEY_NOMBRE], 'Nombre del Producto '+func_color_rgb('(para pre-ver lista parcial)',COLOR_RGB_GREY_1,None), str_comentario_vacio_paraAtrasOMenu + str_comentario_separador + str_comentario_guionlist_paraPreverLista )
			if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_4]' (2 niveles atrás)
				flag_va2nivelesAtras = True; break
			elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
				#Repite pedido de ingreso nombre producto.
				flag_vaANivelRaiz = True;	break
			#•Chequea string que comienza con '-' para 'Comandos de navegacíon de menu' (srings que fueron ingresados como '-algo', se procesan devolviendo flag_ComandoNavegacion = -1, para avisar que se debe evaluar fuera, y el string lo devuelve sih '-'.
			elif flag_ComandoNavegacion == -1:
				if datosABuscar == 'list': #funcion validadora 'func_ingresoYValidacion()' recibe '-list' devuelve aviso en parametro de flag con valor -1, y limpia el '-' del string devolviendo este limpio en el parámetro de texto. ([Ej] si se ingresa de entrada 'list' sin '-', no interpreta este flag y lo pasa de como string normal saltando este bloque).
					flag_list_mostrarListaCompleta = True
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
		#•Muestra Lista completa o Búsqueda Laxa:
		#┌W0_4_2
		flag_va1nivelAtras = False
		flag_va2nivelesAtras = False
		flag_vaANivelRaiz = False
		while True: #[~] 'do while'
			#[#Anchor_W0_4_2]
			func_limpiaPantalla()
			if flag_list_mostrarListaCompleta: #ingresó '-list' y muestra todos los productos
				resultadoLista_bool, registrosResultado = dbProceso_muestra_completa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE)
				if not resultadoLista_bool:
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					flag_vaANivelRaiz = True; break
				#}
				#else: sigue y pide id
			else: #ingresó nombre y muestra coincidencias
				#•Muestra Registros coincidentes con el Nombre ingresado:
				print()
				print('» Candidatos a Eliminar. ',end='')
				print( f'Productos coincidentes con: "'+func_color_rgb(datosABuscar,COLOR_RGB_ORANGE_2,BOLD)+'"')
				resultadoBusqueda_bool, registrosResultado = dbProceso_busqueda_laxa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar)
				#↑La misma función de db…() Muestra / Devuelve True si hay coincidencias, False si no.
				if not resultadoBusqueda_bool:
					#•Muestra no hay resultados:
					#↑La misma función de db…() Muestra #print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan con \033[1m"{datosABuscar}"\033[0m',COLOR_RGB_RED_2,None))
					#input('\n'+ func_color_rgb(str_mensaje_detieneHastaEnterVaAProseguir,COLOR_RGB_GREY_1,None))
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					flag_va1nivelAtras = True; break
				#else (true) #sigue y pide id
				#}
			#}
			#_
			print()
			#•Hay posibles Eliminables:
			#•Pide ID para Elegir cual de los Candidatos encontrados Eliminar.
			#┌W0_4_2_1
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				#[#Anchor_W0_4_2_1]
				flag_ComandoNavegacion, idAEliminar = func_ingresoYValidacion( grilla_campos_tipo[KEY_ID], KEY_ID, str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
				if flag_ComandoNavegacion == 1:
					flag_va2nivelesAtras = True; break
				elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
					#Repite pedido de ingreso nombre producto.
					flag_vaANivelRaiz = True; break
				#}
				#««[ proceso ]»»
				#•Verifica si el registro existe en la DB ([no] entre los devueltos)
				resultadoBusqueda_idAEliminar_bool, registrosResultado = dbProceso_busqueda_exacta(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_ID,idAEliminar ,True) #Ultimo parámetro opcional modoSilencioso=True para que solo devuelva y no imprima nada.
				if not resultadoBusqueda_idAEliminar_bool:
					print(f'{func_color_rgb('[!]', COLOR_RGB_RED_1, BOLD)} Ese "{func_color_rgb(KEY_ID, COLOR_RGB_CIAN_1)}" no corresponde con ningún registro. Vuelva a intentar')
					print()
					continue #Repite Solicitud de id de registro a afectar.
				#else: Existía registro con ese id.
				break #Sigue adelante.
				#}
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			if flag_vaANivelRaiz: break
			#}
			#└W0_4_2_1
			#_
			print()
			#•Pide confirmación (si es ese registro el que se desea eliminar)
			#┌
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				print(f'Está a punto de eliminarse el Producto con "{func_color_rgb(KEY_ID, COLOR_RGB_CIAN_1)}": {func_color_rgb(idAEliminar, COLOR_RGB_ORANGE_2,BOLD)}')
				func_imprime_grillaRegistros( registrosResultado, '» Producto a Eliminar:' ) #Lista con 0,1,o más Diccionarios (c/u 1 registro (por 1 resultado).
				print()
				confirma = input('[?] ¿Confirma Eliminación? ' + func_color_rgb('(s/n)',COLOR_RGB_GREY_1,None) + ': ').strip().lower()
				if confirma == 'n' :
					#func_limpiaPantalla()
					#flag_va2nivelesAtras = True; break
					flag_va1nivelAtras = True; break
					#flag_vaANivelRaiz = True;	#break
				elif confirma == 's' :
					break
					#sigue proceso
				#else
				print('Opción inválida')
				continue
				#}
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			if flag_vaANivelRaiz: break
			#└
			#_
			#««[ proceso ]»»
			#•Elimina:
			resultadoEliminacion_bool, diccionarioRegistroEliminado = dbProceso_elimina_porId( DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,idAEliminar ) #diccionarioRegistroEliminado es registro o bien {} si no tuvo exito.
			#↑La misma función de db…() Muestra / Devuelve True si hay coincidencias, False si no.
			#↑La misma función de db…() ya Valida internamente y si no encuentra registro con ese id imprime mensaje.
			if resultadoEliminacion_bool:
				func_limpiaPantalla()
				func_imprimeTituloOpcionActual('4') #'4': 'Eliminar producto'
				print(f"{func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Baja exitosa.")
				func_imprime_grillaRegistros( diccionarioRegistroEliminado, '» Producto eliminado:' ) #Lista con 0,1,o más Diccionarios (c/u 1 registro (por 1 resultado).
				#print('\n'+'Lista actualizada:')
				#Muestra Tabla
				func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAMenu)
				#dbProceso_muestra_completa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE)
				flag_va1nivelAtras = True; break
			else:
				print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo Eliminar el Producto.')
				#↑Redundante, dbProceso_elimina_porId() ya Valida internamente y si no encuentra registro con ese id imprime mensaje.
				func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
				str_mensaje_detieneHastaEnterVaAProseguir
				flag_va1nivelAtras = True; break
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


def opcionMenu_modificar():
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
			func_imprimeTituloOpcionActual('5') #'5': 'Modificar producto'
			datosABuscar = '' #nombre
			#•Pide Nombre a Buscar para acotar preselección (o -list para ver registros y sus ids)
			flag_list_mostrarListaCompleta = False
			flag_ComandoNavegacion, datosABuscar = func_ingresoYValidacion( grilla_campos_tipo[KEY_NOMBRE], 'Nombre del Producto '+func_color_rgb('(para pre-ver lista parcial)',COLOR_RGB_GREY_1,None), str_comentario_vacio_paraAtrasOMenu + str_comentario_separador + str_comentario_guionlist_paraPreverLista )
			if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_5]' (2 niveles atrás)
				flag_va2nivelesAtras = True; break
			elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
				#Repite pedido de ingreso nombre producto.
				flag_vaANivelRaiz = True; break
			#•Chequea string que comienza con '-' para 'Comandos de navegacíon de menu' (srings que fueron ingresados como '-algo', se procesan devolviendo flag_ComandoNavegacion = -1, para avisar que se debe evaluar fuera, y el string lo devuelve sih '-'.
			elif flag_ComandoNavegacion == -1:
				if datosABuscar == 'list': #funcion validadora 'func_ingresoYValidacion()' recibe '-list' devuelve aviso en parametro de flag con valor -1, y limpia el '-' del string devolviendo este limpio en el parámetro de texto. ([Ej] si se ingresa de entrada 'list' sin '-', no interpreta este flag y lo pasa de como string normal saltando este bloque).
					flag_list_mostrarListaCompleta = True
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
		#•Muestra Lista completa o Búsqueda Laxa:
		#┌W0_5_2
		flag_va1nivelAtras = False
		flag_va2nivelesAtras = False
		flag_vaANivelRaiz = False
		while True: #[~] 'do while'
			#[#Anchor_W0_5_2]
			func_limpiaPantalla()
			if flag_list_mostrarListaCompleta: #ingresó '-list' y muestra todos los productos
				resultadoLista_bool, registrosResultado = dbProceso_muestra_completa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE)
				if not resultadoLista_bool:
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					flag_vaANivelRaiz = True; break
				#}
				#else: sigue y pide id
			else: #ingresó nombre y muestra coincidencias
				#•Muestra Registros coincidentes con el Nombre ingresado:
				print()
				print('» Candidatos a Modificar. ',end='')
				print( f'Productos coincidentes con: "'+func_color_rgb(datosABuscar,COLOR_RGB_ORANGE_2,BOLD)+'"')
				resultadoBusqueda_bool, registrosResultado = dbProceso_busqueda_laxa(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_NOMBRE,datosABuscar)
				#↑La misma función de db…() Muestra / Devuelve True si hay coincidencias, False si no.
				if not resultadoBusqueda_bool:
					#•Muestra no hay resultados:
					#↑La misma función de db…() Muestra #print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan con \033[1m"{datosABuscar}"\033[0m',COLOR_RGB_RED_2,None))
					#input('\n'+ func_color_rgb(str_mensaje_detieneHastaEnterVaAProseguir,COLOR_RGB_GREY_1,None))
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					flag_va1nivelAtras = True; break
				#else (true) #sigue y pide id
				#}
			#}
			#_
			print()
			#•Hay posibles Modificables:
			#•Pide ID para Elegir cual de los Candidatos encontrados Modificar.
			#┌W0_5_2_1
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				#[#Anchor_W0_5_2_1]
				flag_ComandoNavegacion, idAModificar = func_ingresoYValidacion( grilla_campos_tipo[KEY_ID], KEY_ID, str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
				if flag_ComandoNavegacion == 1:
					flag_va2nivelesAtras = True; break					
				elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
					#Repite pedido de ingreso nombre producto.
					flag_vaANivelRaiz = True; break
				#}
				#««[ proceso ]»»
				#•Verifica si el registro existe en la DB ([no] entre los devueltos)
				resultadoBusqueda_idAModificar_bool, registrosResultado = dbProceso_busqueda_exacta(DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_ID,idAModificar ,True) #Ultimo parámetro opcional modoSilencioso=True para que solo devuelva y no imprima nada.
				if not resultadoBusqueda_idAModificar_bool:
					print(f'{func_color_rgb('[!]', COLOR_RGB_RED_1, BOLD)} Ese "{func_color_rgb(KEY_ID, COLOR_RGB_CIAN_1)}" no corresponde con ningún registro. Vuelva a intentar')
					print()
					continue #Repite Solicitud de id de registro a afectar.
				#else: Existía registro con ese id.
				#[Muestra]print('registrosResultado: '+str(registrosResultado))
				break #Sigue adelante.
				#}
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			if flag_vaANivelRaiz: break
			#}
			#└W0_5_2_1
			#_

			print()
			#print(f'Está por modificar el Producto:')
			func_imprime_grillaRegistros( registrosResultado, '» Está por modificar el Producto:' ) #Lista con 0,1,o más Diccionarios (c/u 1 registro (por 1 resultado).
			#.
			#┌W0_5_2_2
			#•Pide campos a modificar / o cancelación (si se eligió un registro erroneo):
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				#[#Anchor_W0_5_2_2]
				print()
				print('¿Que campo va a Modificar?:')
				for opc, (campo_nombre, campo_tipo) in enumerate(grilla_campos_tipo.items(), start=1):
					#print(f'{func_color_rgb(f"{opc}.",COLOR_RGB_YELLOW_1,BOLD)} {campo_nombre}')
					if campo_nombre != KEY_ID: #Saltea id ya que no debe ser modificable.
						print(f'{func_color_rgb(str(opc)+".",COLOR_RGB_YELLOW_1,BOLD)} {campo_nombre}')
					else:
						print(f'{func_color_rgb(str(opc)+".",COLOR_RGB_GREY_1,BOLD)} {func_color_rgb(campo_nombre +' (no permitido)',COLOR_RGB_GREY_1,NORMAL)}')
				#}
				print()
				flag_ComandoNavegacion, opcionCampoAModificar = func_ingresoYValidacion( 'int', 'Opc. n°', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
				if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_5]' (2 niveles atrás)
					#Directo retrocede 2 niveles - Porque aquí no sirve ir atrás solo 1 nivel porque allí Repite impresion de Lista y Solicitud de Nro de orden (registro) a afectar.
					flag_va2nivelesAtras = True; break #vuelve a pedir id
				elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
					#Repite pedido de ingreso nombre producto.
					flag_vaANivelRaiz = True; break
				#}
				#•Verifica si opción ingresada es valida:
				flag_opcionCampoAModificar_valida = False
				for opc, (campo_nombre, campo_tipo) in enumerate(grilla_campos_tipo.items(), start=1):
					if str(opcionCampoAModificar) == str(opc) and campo_nombre != KEY_ID: #Saltea id ya que no debe ser modificable.
						opcionCampoAModificar_campoTipo = campo_tipo
						opcionCampoAModificar_campoNombre = campo_nombre
						flag_opcionCampoAModificar_valida = True
					#}
				#}
				if not flag_opcionCampoAModificar_valida: #invalida
					print(f'{func_color_rgb('[!]', COLOR_RGB_RED_1, BOLD)} La opción "{func_color_rgb(opcionCampoAModificar,COLOR_RGB_ORANGE_2,BOLD)}" no es válida.')	
					print('Vuelva a intentar')
					print()
					continue #Repite Solicitud de Campo a Modificar
				#}
				#else:
				#Sigue adelante.
				#_
				print()
				#•Pide valor a insertar:
				#┌W0_5_2_2_1
				flag_va1nivelAtras = False
				flag_va2nivelesAtras = False
				flag_vaANivelRaiz = False
				while True: #[~] 'do while'
					#[#Anchor_W0_5_2_2_1]
					#Según tipo de dato del campo elegido, valida distinto:
					#[Muestra]print('str(registrosResultado[0][opcionCampoAModificar_campoNombre]: '+str(registrosResultado[0][opcionCampoAModificar_campoNombre]) )
					print(f'Valor actual del campo "{func_color_rgb(opcionCampoAModificar_campoNombre,COLOR_RGB_CIAN_1)}": {func_color_rgb(registrosResultado[0][opcionCampoAModificar_campoNombre],COLOR_RGB_ORANGE_2,BOLD)}') #diccionarioRegistrosResultado[0][opcionCampoAModificar_campoNombre] porque es un solo registro (diccionario) de resultado
					flag_ComandoNavegacion, datosAInsertar = func_ingresoYValidacion( opcionCampoAModificar_campoTipo, opcionCampoAModificar_campoNombre+ func_color_rgb(' (Nuevo valor)',COLOR_RGB_GREY_1,NORMAL), str_comentario_vacio_paraAtrasOMenu ) #recibe Lista con 2 elementos.
					if flag_ComandoNavegacion == 1: #va a 
						flag_va1nivelAtras = True; break
					elif flag_ComandoNavegacion == 0: #va a Nivel raiz (sale a Menú)
						#Repite pedido de ingreso nombre producto.
						flag_vaANivelRaiz = True; break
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
				#└W0_5_2_2_1
				#_
				#««[ proceso ]»»
				##•Modifica:
				#[Muestra]print ( f'modificará: Campo DB: {opcionCampoAModificar_campoNombre} (tipo: {opcionCampoAModificar_campoTipo}) | Dato: {datosAInsertar}')
				diccionarioRegistroModificado = registrosResultado #[!][Referencia] ambas apuntan a la misma. Es para que pise y al volver a ese paso tome la situacion actual.
				resultadoModificacion_bool, diccionarioRegistroModificado = dbProceso_modifica( DB_ARCHIVO_NOMBRE,DB_TABLA_NOMBRE,KEY_ID,idAModificar,opcionCampoAModificar_campoNombre,datosAInsertar ) #idAModificar: registro a modificar; opcionCampoAModificar_campoNombre,datosAInsertar: campo a modificar (nombre de campo y valor)
				#↑La misma función de db…() Muestra / Devuelve True si hay coincidencias, False si no.
				if resultadoModificacion_bool:
					func_limpiaPantalla()
					func_imprimeTituloOpcionActual('5') #'5': 'Modificar producto'
					#[?]print()
					print(f"{func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Modificación exitosa.")
					#[Muestra]print('diccionarioRegistroModificado: '+str(diccionarioRegistroModificado))
					#Muestra Tabla:
					func_imprime_grillaRegistros( diccionarioRegistroModificado, '» Producto modificado:' ) #Lista con 0,1,o más Diccionarios (c/u 1 registro (por 1 resultado).
					#[x][!](ya se igualó por regferencia arribma) registrosResultado = copy.deepcopy(diccionarioRegistroModificado) #copia, no referencia#[Importante] Actualiza variable para que tenga el nuevo valor de lectura:
					print()
					print('(Puede modificar más campos)')
					continue #conserva Id elegido, repite pedido de Campo a modificar y luego Valor
					#[opcion] flag_va1nivelAtras = True; break #va a lista pre-seleccion y pide nuevamente id.
				else:
					print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo Modificar el Producto.')
					func_detieneHastaPulsarEnter(str_mensaje_detieneHastaEnterVaAProseguir) #str_mensaje_detieneHastaEnterVaAProseguir → '[Enter] para seguir'
					continue #conserva Id elegido, repite pedido de Campo a modificar y luego Valor
					#[opcion] flag_va1nivelAtras = True; break #va a lista pre-seleccion y pide nuevamente id.
				#}
				#___
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			if flag_vaANivelRaiz: break
			#}
			#└W0_5_2_2
		#}
		if flag_va1nivelAtras: continue
		if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
		if flag_vaANivelRaiz: break
		#└W0_5_2
		#_	
	#}
	#[x][antiguo]if flag_va1nivelAtras: continue
	#[x][antiguo]if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
	#[x][antiguo]#[Aca ya no pq el while menu no lo quiero saltar] if flag_vaANivelRaiz: break
	#[x][antiguo]#└/W0_5
#}
