#___Inclusiones___ __________________________________________________
import sqlite3
from pathlib import Path
from m_constantes import *              #Constanes Globales. Antes que funciones (pueden requerir estas constantes).
from m_color import *                   #Funciones Color. Antes de 'm_configuracion.py'.
from m_vista import *                   #Tablas, Cuadros contenedores de texto, etc.



#___DB___ __________________________________________________

def db_conectar( param_archivoSinRuta ):
	'''Genera DB en mismo directorio de 'main.py'.
	'''
	BASE = Path(__file__).resolve().parent
	archivoConRuta = BASE / param_archivoSinRuta
	return sqlite3.connect( archivoConRuta )
#}

def dbProceso_creaTabla_productos( db_archivoSinRuta, db_tabla_nombre ):
	#Crear la tabla
	print("(proceso 'dbProceso_creaTabla_productos()' )")	
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		query = '''
		CREATE TABLE IF NOT EXISTS '''+db_tabla_nombre+''' (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			nombre TEXT NOT NULL UNIQUE,
			descripcion TEXT,
			cantidad INTEGER NOT NULL,
			precio REAL NOT NULL,
			categoria TEXT
		)
		'''
		cursor.execute(query)
		conexion.commit()
		print(f'\n» {func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Tabla creada.')
		#func_imprime_grillaRegistros_header()
		#func_imprime_grillaRegistros_unRegistro(indiceEnQueGenero,Productos[indiceEnQueGenero])				
	except sqlite3.Error as e:
		conexion.rollback()
		print(func_color_rgb('[x] Error: '+str(e), COLOR_RGB_RED_1, BOLD),end=' ')
		print('No se pudo Crear la Tabla.')
	finally:
		conexion.close()
#}

def dbProceso_alta( db_archivoSinRuta, db_tabla_nombre, datosAInsertar ):
	'''
	Parámetros:
		·db_archivoSinRuta: Nombre de archivo DB.
		·db_tabla_nombre: Nombre de Tabla.
		·datosAInsertar: Diccionario con los Campos de un un Registro a agregar.
	'''
	#[Muestra] print('dicc_registro: '+str(datosAInsertar))
	#proceso Alta
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
	#	#[x]func_busqueda_siExacto_caseInsensitive( conexion, tabla, nombre )
		query = 'INSERT INTO '+db_tabla_nombre+' (nombre, descripcion, cantidad, precio, categoria) VALUES(?,?,?,?,?)'
		cursor.execute(query, (datosAInsertar[KEY_NOMBRE],datosAInsertar[KEY_DESCRIPCION], datosAInsertar[KEY_CANTIDAD], datosAInsertar[KEY_PRECIO], datosAInsertar[KEY_CATEGORIA]))
		conexion.commit()
		print(f'\n» {func_color_rgb('[v] ',COLOR_RGB_GREEN_1,BOLD)}Se agregó:')
		#[Hacer]print('[…]Mostrar')
		#func_imprime_grillaRegistros_header()
		#func_imprime_grillaRegistros_unRegistro(indiceEnQueGenero,Productos[indiceEnQueGenero])				
	except sqlite3.Error as e:
		conexion.rollback()
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar el Alta.')
	finally:
		conexion.close()
#}

def dbProceso_modifica( db_archivoSinRuta, db_tabla_nombre, campo, dato, campoId ):
	'''
	Parámetros:
		·db_archivoSinRuta: Nombre de archivo DB.
		·db_tabla_nombre: Nombre de Tabla.
		·campo: Campo de DB a modificar.
		·dato: Contenido a insertar.
		·campoId: indica en que registro aplicar (modificación).
	'''
	#[Muestra]
	print('registro id: '+ str(campoId) +' | campo: '+str(campo)+' | dato: '+str(dato))
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		#•Modifica
		query = 'UPDATE '+db_tabla_nombre+' SET '+campo+' = ? WHERE '+KEY_ID+' = ?'
		cursor.execute(query, (dato, campoId))
		flag_operacionExitosa = False
		if cursor.rowcount > 0: flag_operacionExitosa = True
		#_
		if flag_operacionExitosa:
			#•Captura Registro afectado para devolver
			query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+KEY_ID+' = ?'
			cursor.execute(query, (campoId,))
			registroAMostrar_valores = cursor.fetchone() #1 registro con campos
			registroAMostrar_headers = [col[0] for col in cursor.description]
			#[Muestra]print('registroAMostrar_valores: '+str(registroAMostrar_valores))
			#[Muestra]print('registroAMostrar_headers: '+str(registroAMostrar_headers))
			registroAMostrar = {}
			if registroAMostrar_valores:
				registroAMostrar = dict(zip(registroAMostrar_headers, registroAMostrar_valores))
			#}
			conexion.commit()
			#•Informa y Devuelve
			print(f'\n» {func_color_rgb('[v] ',COLOR_RGB_GREEN_1,BOLD)}Modificación exitosa:')
			#print(f'\n» {func_color_rgb('[v] ',COLOR_RGB_GREEN_1,BOLD)}Se agregó:')
			return True, registroAMostrar
		else:
			print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar la Modificación.')
			return False, {}
		#}					
	except sqlite3.Error as e:
		conexion.rollback()
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar el Alta.')
		return False, {}
	finally:
		conexion.close()
#}

def dbProceso_busqueda_exacta( db_archivoSinRuta, db_tabla_nombre, keyCampo, datoABuscar ):
	'''
	Parámetros:
		·db_archivoSinRuta: Nombre de archivo DB.
		·db_tabla_nombre: Nombre de Tabla.
		·datoABuscar: Valor a buscar en un campo.
		·keyCampo: Campo en el que busca.
	'''
	#ResultadosDeBusqueda_exacta = func_busqueda_siExacto_caseInsensitive(datosAInsertar[KEY_NOMBRE], Productos) #func_busca(datosAInsertar[KEY_NOMBRE], listaDondeBuscar) #busqueda laxa, da coincidencia si el termino buscado es parte del producto existente.
	print('\n'+func_color_rgb('a)',None,1)+' Búsqueda Exacta '+func_color_rgb('(si Texto es idéntico al Nombre completo de algún producto)(Case-Insensitive)',COLOR_RGB_GREY_1,None)+':')
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+keyCampo+' = ? COLLATE NOCASE' #COLLATE NOCASE: Case-Insensitive
		cursor.execute(query, (datoABuscar,))
		conexion.commit()
		registros = cursor.fetchall()
		registro_headers = [col[0] for col in cursor.description]
		if not registros:
			print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan \'exactamente\' con \033[1m"{datoABuscar}"\033[0m',COLOR_RGB_RED_2,None))
			return
		#}
		#Muestra Tabla
		func_imprime_grillaRegistros( registro_headers, registros, '» Lista de Productos:' )
	except sqlite3.Error as e:
		conexion.rollback()
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar la búsqueda.')
	finally:
		conexion.close()
#}

def dbProceso_busqueda_laxa( db_archivoSinRuta, db_tabla_nombre, keyCampo, datoABuscar ):
	'''
	Parámetros:
		·db_archivoSinRuta: Nombre de archivo DB.
		·db_tabla_nombre: Nombre de Tabla.
		·datoABuscar: Valor a buscar en un campo.
		·keyCampo: Campo en el que busca.
	'''
	#ResultadosDeBusqueda_exacta = func_busqueda_siExacto_caseInsensitive(datosAInsertar[KEY_NOMBRE], Productos) #func_busca(datosAInsertar[KEY_NOMBRE], listaDondeBuscar) #busqueda laxa, da coincidencia si el termino buscado es parte del producto existente.
	print('\n'+func_color_rgb('b)',None,1)+' Búsqueda Laxa '+func_color_rgb('(si Texto existe como \'parte de\' algún Nombre de producto)(Case-Insensitive)',COLOR_RGB_GREY_1,None)+':')
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+keyCampo+' LIKE ?' #No hace falta COLLATE NOCASE, LIKE ya es Case-Insensitive.
		cursor.execute(query, ("%"+datoABuscar+"%",))
		conexion.commit()
		registros = cursor.fetchall()
		registro_headers = [col[0] for col in cursor.description]
		if not registros:
			print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan \'parcialmente\' con \033[1m"{datoABuscar}"\033[0m',COLOR_RGB_RED_2,None))
			return False
		#}
		#Muestra Tabla
		func_imprime_grillaRegistros( registro_headers, registros, '» Lista de Productos:' )
		return True
	except sqlite3.Error as e:
		conexion.rollback()
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar la búsqueda.')
		return False
	finally:
		conexion.close()
#}

def dbProceso_elimina_porId( db_archivoSinRuta, db_tabla_nombre, campoId ):
	'''
	Parámetros:
		·db_archivoSinRuta: Nombre de archivo DB.
		·db_tabla_nombre: Nombre de Tabla.
		·campoId: indica en que registro aplicar (borrado).
	'''
	#[x][Muestra]print('\n'+'Eliminación de Registro con \''+KEY_ID+'\': \''+campoId+'\'')
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		#•Captura Registro afectado para devolver
		query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+KEY_ID+' = ?'
		cursor.execute(query, (campoId,))
		registroAMostrar_valores = cursor.fetchone() #1 registro con campos
		registroAMostrar_headers = [col[0] for col in cursor.description]
		#[Muestra]print('registroAMostrar_valores: '+str(registroAMostrar_valores))
		#[Muestra]print('registroAMostrar_headers: '+str(registroAMostrar_headers))
		registroAMostrar = {}
		if registroAMostrar_valores:
			registroAMostrar = dict(zip(registroAMostrar_headers, registroAMostrar_valores))
		#}	
		#_
		#•Elimina		
		query = 'DELETE FROM '+db_tabla_nombre+' WHERE '+KEY_ID+' = ?'
		cursor.execute(query, (campoId,))
		flag_operacionExitosa = False
		if cursor.rowcount > 0: flag_operacionExitosa = True
		conexion.commit()
		#_
		#•Informa y Devuelve
		if flag_operacionExitosa:
			print(f'\n» {func_color_rgb('[v] ',COLOR_RGB_GREEN_1,BOLD)} Producto con '+KEY_ID+': \''+campoId+'\' eliminado.')
			return True, registroAMostrar
		else:
			print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se encontró Producto con '+KEY_ID+': \''+campoId+'\'')
			return False, {}
		#}
	except sqlite3.Error as e:
		conexion.rollback()
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo Eliminar el Producto.')
		return False, {}
	finally:
		conexion.close()
#}

def dbProceso_muestra_completa( db_archivoSinRuta, db_tabla_nombre ):
	#[x]print('(Proceso Búsqueda)')
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	#Proceso busqueda
	conexion.execute("BEGIN TRANSACTION")
	try:
		query = 'SELECT * FROM '+db_tabla_nombre
		cursor.execute(query)
		registros = cursor.fetchall()
		registro_headers = [col[0] for col in cursor.description]
		if not registros:
			print(func_color_rgb(str_mensaje_ErrorListaSinProductos, COLOR_RGB_YELLOW_1, None))
			return False
		#}
		#Muestra Tabla
		func_imprime_grillaRegistros( registro_headers, registros, '» Lista de Productos:' )
		#[x] En Select no hace falta conexion.commit()
		return True
	except sqlite3.Error as e:
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'')
		conexion.rollback()
		return False
	finally:
		conexion.close()
#}