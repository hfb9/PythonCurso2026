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
		print(f'{func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Tabla creada.')
	except sqlite3.Error as e:
		conexion.rollback()
		#[!]No mostrar código de error 'e', por seguridad.
		print(func_color_rgb('[x] Error: '+str(e), COLOR_RGB_RED_1, BOLD),end=' ')
		print('No se pudo Crear la Tabla.')
	finally:
		conexion.close()
#}

def dbProceso_alta( db_archivoSinRuta, db_tabla_nombre, datosAInsertar, modoSilencioso=False ):
	'''
	En DB, Tabla, campo Nombre definido como UNIQUE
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
		query = 'INSERT INTO '+db_tabla_nombre+' (nombre, descripcion, cantidad, precio, categoria) VALUES(?,?,?,?,?)'
		cursor.execute(query, (datosAInsertar[KEY_NOMBRE],datosAInsertar[KEY_DESCRIPCION], datosAInsertar[KEY_CANTIDAD], datosAInsertar[KEY_PRECIO], datosAInsertar[KEY_CATEGORIA]))
		nuevo_id = cursor.lastrowid
		#_
		flag_obtuvoResultados = cursor.rowcount > 0 #[=] bool(cursor.rowcount > 0), porque > ya devuelve bool
		#_
		flag_obtuvoResultados_2 = False #necesario aca porque luego se usa en un if, y si no entró en el otro if antes no estará definido.
		if flag_obtuvoResultados:
			#•Captura Registro afectado para devolver
			query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+KEY_ID+' = ?'
			cursor.execute(query, (nuevo_id,))
			#_
			registrosObtenidos_valores = cursor.fetchall() #[↑]
			registrosObtenidos_headers = [col[0] for col in cursor.description] #[↑]
			registrosADevolver = [] #[↑]
			#_
			flag_obtuvoResultados_2 = bool(registrosObtenidos_valores) #True si tiene algo, False si None, 0, ''.
			#_
			if flag_obtuvoResultados:
				for registro in registrosObtenidos_valores:
					registrosADevolver.append( dict(zip(registrosObtenidos_headers, registro)) )
				#}
			#}
			#[Muestra] print('(int) registrosADevolver: '+str(registrosADevolver))
		#}
		#_
		conexion.commit()
		#•Informa y Devuelve
		if not flag_obtuvoResultados:
			print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo agregar el Producto')
			return False, []
		elif not flag_obtuvoResultados_2:
			#Sería raro que diera esta condición.
			print(func_color_rgb('[±] Error: ', COLOR_RGB_ORANGE_1, BOLD)+'Alta exitosa / No se pudo leer el nuevo registro')
			return False, []
		#else:
		if modoSilencioso is not True: print(f'{func_color_rgb('[v] ',COLOR_RGB_GREEN_1,BOLD)}Alta exitosa.')			
		#}
		return True, registrosADevolver
	except sqlite3.Error as e:
		conexion.rollback()
		#(Acá no porque sería por un error, no por falta de resultados) if modoSilencioso is not True:
		#[!]No mostrar código de error 'e', por seguridad.
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar el Alta.')
		return False, []
	finally:
		conexion.close()
#}

def dbProceso_modifica( db_archivoSinRuta, db_tabla_nombre, keyCampoBusqueda, datoCampoBusqueda, keyCampoAModificar, datoCampoAModificar, modoSilencioso=False ):
	'''
	Solo de a 1registro por vez
	_
	Parámetros:
		·db_archivoSinRuta: Nombre de archivo DB.
		·db_tabla_nombre: Nombre de Tabla.
		·keyCampoBusqueda: Nombre de Campo del Registro a modificar.
		·datoCampoBusqueda: Valor para identifdicar el Registro a modificar.
		·keyCampoAModificar: Nombre de Campo a Modificar.
		·datoCampoAModificar: Valor a insertar en el Campo a Modificar.
	Devuelve:
		[=] 'dbProceso_busqueda_exacta()':
	'''
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		#•Modifica registro
		query = 'UPDATE '+db_tabla_nombre+' SET '+keyCampoAModificar+' = ? WHERE '+keyCampoBusqueda+' = ?'
		cursor.execute(query, (datoCampoAModificar, datoCampoBusqueda))
		#_
		flag_obtuvoResultados = cursor.rowcount > 0 #[=] bool(cursor.rowcount > 0), porque > ya devuelve bool
		#_
		#•Lee registro con cambio aplicado, para devolver
		flag_obtuvoResultados_2 = False #necesario aca porque luego se usa en un if, y si no entró en el otro if antes no estará definido.
		if flag_obtuvoResultados:
			query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+keyCampoBusqueda+' = ?'
			cursor.execute(query, (datoCampoBusqueda,))
			#_
			registrosObtenidos_valores = cursor.fetchall() #[↑] (en este caso será una Lista con un solo Diccionario correspondiente a 1 registro)
			registrosObtenidos_headers = [col[0] for col in cursor.description] #[↑]
			registrosADevolver = [] #[↑]
			#_
			flag_obtuvoResultados_2 = bool(registrosObtenidos_valores) #True si tiene algo, False si None, 0, ''. #[=] flag_obtuvoResultados = True if registrosObtenidos_valores else False
			#_
			if flag_obtuvoResultados_2:
				for registro in registrosObtenidos_valores:
					registrosADevolver.append( dict(zip(registrosObtenidos_headers, registro)) )
				#}
			#}
			#_
		#}
		#_
		conexion.commit()
		#_
		#•Informa y Devuelve
		if not flag_obtuvoResultados:
			print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar la Modificación.')
			return False, []
		elif not flag_obtuvoResultados_2:
			#Sería raro que diera esta condición.
			print(func_color_rgb('[±] Error: ', COLOR_RGB_ORANGE_1, BOLD)+'Modificación exitosa / No se pudo leer el nuevo registro')
			return False, []
		#else:
		if modoSilencioso is not True: print(f'{func_color_rgb('[v] ',COLOR_RGB_GREEN_1,BOLD)} Modificación exitosa.')
		#}
		return True, registrosADevolver
	except sqlite3.Error as e:
		conexion.rollback()
		#[!]No mostrar código de error 'e', por seguridad. #
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar la Modificación.')
		return False, []
	finally:
		conexion.close()
#}

def dbProceso_busqueda_exacta( db_archivoSinRuta, db_tabla_nombre, keyCampo, datoABuscar, modoSilencioso=False ):
	'''
	Parámetros:
		·db_archivoSinRuta: Nombre de archivo DB.
		·db_tabla_nombre: Nombre de Tabla.
		·datoABuscar: Valor a buscar en un campo.
		·keyCampo: Campo en el que busca.
		·modoSilencioso: Si se pasa True, hace busqueda sin imprimir ningún mensaje, solo devuelve True/False según haya o no encontrado coincidencia.
	Devuelve:
		·1°: bool: estado de exito de la operación (si encontró resultados o bien si no encontro o falló).
		·2°: Lista de diccionarios 1 por registro.
			·registrosObtenidos_valores:  Lista de Tuplas (c/Tulpa: 1 Registros de resultados)(0, 1, o más).
			·registrosObtenidos_headers:  Tupla de Nombres de Campos (header).
			·registrosADevolver:          Lista de Diccionarios (campo:valor). [{id:1,nombre:'robert'},{id:2,nombre:'gladis'},…]
	'''
	if modoSilencioso is not True: print('\n'+func_color_rgb('a)',None,1)+' Búsqueda Exacta '+func_color_rgb('(si Texto es idéntico al Nombre completo de algún producto)(Case-Insensitive)',COLOR_RGB_GREY_1,None)+':')
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+keyCampo+' = ? COLLATE NOCASE' #COLLATE NOCASE: Case-Insensitive
		cursor.execute(query, (datoABuscar,))
		#_
		registrosObtenidos_valores = cursor.fetchall() #[↑]
		registrosObtenidos_headers = [col[0] for col in cursor.description] #[↑]
		registrosADevolver = [] #[↑]
		#_
		conexion.commit()
		#_
		flag_obtuvoResultados = bool(registrosObtenidos_valores) #True si tiene algo, False si None, 0, ''. #[=] flag_obtuvoResultados = True if registrosObtenidos_valores else False
		#_
		if flag_obtuvoResultados:
			for registro in registrosObtenidos_valores:
				registrosADevolver.append( dict(zip(registrosObtenidos_headers, registro)) )
			#}
		#}
		#[Muestra] print('(int) registrosADevolver: '+str(registrosADevolver))
		#_
		#•Informa y Devuelve
		if not flag_obtuvoResultados:
			if modoSilencioso is not True: print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan \'exactamente\' con \033[1m"{datoABuscar}"\033[0m',COLOR_RGB_RED_2,None))
			return False, []
		#}
		if modoSilencioso is not True: func_imprime_grillaRegistros( registrosADevolver, '» Lista de Productos:' )
		return True, registrosADevolver
	except sqlite3.Error as e:
		conexion.rollback()
		#(Acá no porque sería por un error, no por falta de resultados) if modoSilencioso is not True:
		#[!]No mostrar código de error 'e', por seguridad.
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar la búsqueda.')
		return False, []
	finally:
		conexion.close()
#}

def dbProceso_busqueda_laxa( db_archivoSinRuta, db_tabla_nombre, keyCampo, datoABuscar, modoSilencioso=False ):
	'''
	[=] 'dbProceso_busqueda_exacta()'
	'''
	if modoSilencioso is not True: print('\n'+func_color_rgb('b)',None,1)+' Búsqueda Laxa '+func_color_rgb('(si Texto existe como \'parte de\' algún Nombre de producto)(Case-Insensitive)',COLOR_RGB_GREY_1,None)+':')
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+keyCampo+' LIKE ?' #No hace falta COLLATE NOCASE, LIKE ya es Case-Insensitive.
		cursor.execute(query, ("%"+datoABuscar+"%",))
		#_
		registrosObtenidos_valores = cursor.fetchall() #[↑]
		registrosObtenidos_headers = [col[0] for col in cursor.description] #[↑]
		registrosADevolver = [] #[↑]
		#_
		conexion.commit()
		#_
		flag_obtuvoResultados = bool(registrosObtenidos_valores) #True si tiene algo, False si None, 0, ''. #[=] flag_obtuvoResultados = True if registrosObtenidos_valores else False
		#_
		if flag_obtuvoResultados:
			for registro in registrosObtenidos_valores:
				registrosADevolver.append( dict(zip(registrosObtenidos_headers, registro)) )
			#}
		#}
		#[Muestra] print('(int) registrosADevolver: '+str(registrosADevolver))
		#_
		#•Informa y Devuelve
		if not flag_obtuvoResultados:
			if modoSilencioso is not True: print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan \'parcialmente\' con \033[1m"{datoABuscar}"\033[0m',COLOR_RGB_RED_2,None))
			return False, []
		#}
		if modoSilencioso is not True: func_imprime_grillaRegistros( registrosADevolver, '» Lista de Productos:' )
		return True, registrosADevolver
	except sqlite3.Error as e:
		conexion.rollback()
		#(Acá no porque sería por un error, no por falta de resultados) if modoSilencioso is not True:
		#[!]No mostrar código de error 'e', por seguridad.
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo concretar la búsqueda.')
		return False, []
	finally:
		conexion.close()
#}

def dbProceso_elimina_porId( db_archivoSinRuta, db_tabla_nombre, campoId ):
	'''
	Parámetros:
		·db_archivoSinRuta: Nombre de archivo DB.
		·db_tabla_nombre: Nombre de Tabla.
		·campoId: indica en que registro aplicar (Eliminación).
	'''
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		#•Captura Registro afectado para devolver
		query = 'SELECT * FROM '+db_tabla_nombre+' WHERE '+KEY_ID+' = ?'
		cursor.execute(query, (campoId,))
		#_
		registrosObtenidos_valores = cursor.fetchall() #[↑]
		registrosObtenidos_headers = [col[0] for col in cursor.description] #[↑]
		registrosADevolver = [] #[↑]
		#_
		flag_obtuvoResultados = bool(registrosObtenidos_valores) #True si tiene algo, False si None, 0, ''. #[=] flag_obtuvoResultados = True if registrosObtenidos_valores else False
		#[x][Muestra]print('flag_obtuvoResultados: '+str(flag_obtuvoResultados))
		#_
		if flag_obtuvoResultados:
			for registro in registrosObtenidos_valores:
				registrosADevolver.append( dict(zip(registrosObtenidos_headers, registro)) )
			#}
		#}
		#[Muestra] print('(int) registrosADevolver: '+str(registrosADevolver))
		#_		
		#•Elimina
		flag_obtuvoResultados_2 = False #necesario aca porque luego se usa en un if, y si no entró en el otro if antes no estará definido.
		if flag_obtuvoResultados: #solo intenta eliminar si existe el registro
			query = 'DELETE FROM '+db_tabla_nombre+' WHERE '+KEY_ID+' = ?'
			cursor.execute(query, (campoId,))			
			flag_obtuvoResultados_2 = cursor.rowcount > 0 #[=] bool(cursor.rowcount > 0), porque > ya devuelve bool
		#}
		#_
		conexion.commit()
		#•Informa y Devuelve
		if not flag_obtuvoResultados:
			print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se encontró Producto con '+KEY_ID+': \''+campoId+'\'')
			return False, []
		elif not flag_obtuvoResultados_2:
			print(func_color_rgb('[x] Error: ', COLOR_RGB_RED_1, BOLD)+'No se pudo Eliminar el Producto con '+KEY_ID+': \''+campoId+'\'')
			return False, []
		#else:
		print(f'{func_color_rgb('[v] ',COLOR_RGB_GREEN_1,BOLD)} Producto con '+KEY_ID+': \''+campoId+'\' eliminado.')
		return True, registrosADevolver
	except sqlite3.Error as e:
		conexion.rollback()
		#[!]No mostrar código de error 'e', por seguridad.
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'No se pudo Eliminar el Producto.')
		return False, []
	finally:
		conexion.close()
#}

def dbProceso_muestra_completa( db_archivoSinRuta, db_tabla_nombre, modoSilencioso=False ):
	'''
	[=] 'dbProceso_busqueda_exacta()'
	'''
	conexion = db_conectar(db_archivoSinRuta)
	cursor = conexion.cursor()
	conexion.execute("BEGIN TRANSACTION")
	try:
		query = 'SELECT * FROM '+db_tabla_nombre
		cursor.execute(query)
		#_
		registrosObtenidos_valores = cursor.fetchall() #[↑]
		registrosObtenidos_headers = [col[0] for col in cursor.description] #[↑]
		registrosADevolver = [] #[↑]
		#_
		conexion.commit()
		#_
		flag_obtuvoResultados = bool(registrosObtenidos_valores) #True si tiene algo, False si None, 0, ''. #[=] flag_obtuvoResultados = True if registrosObtenidos_valores else False
		#_
		if flag_obtuvoResultados:
			for registro in registrosObtenidos_valores:
				registrosADevolver.append( dict(zip(registrosObtenidos_headers, registro)) )
			#}
		#}
		#[Muestra] print('(int) registrosADevolver: '+str(registrosADevolver))
		#_
		#•Informa y Devuelve
		if not flag_obtuvoResultados:
			if modoSilencioso is not True: print(' '+func_color_rgb(str_mensaje_ErrorListaSinProductos, COLOR_RGB_YELLOW_1, None))
			return False, []
		#}
		if modoSilencioso is not True: func_imprime_grillaRegistros( registrosADevolver, '» Lista de Productos:' )
		return True, registrosADevolver	
	except sqlite3.Error as e:
		conexion.rollback()
		#[!]No mostrar código de error 'e', por seguridad.
		print(func_color_rgb('[x] Error: '+str(e)+'; ', COLOR_RGB_RED_1, BOLD)+'')
		return False, []
	finally:
		conexion.close()
#}