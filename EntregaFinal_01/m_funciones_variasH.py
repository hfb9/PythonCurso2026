
#___Inclusiones___ __________________________________________________
from m_constantes import *              #Constantes Globales. Antes que funciones (pueden requerir estas constantes).
from m_configuracion import *           #Parametros iniciales, Variables Globales, etc.

from m_vista import *                   #Tablas, Cuadros contenedores de texto, Color, etc.
from m_funciones_variasH import *       #…



#___Ingreso - Validación___ __________________________________________________

def func_ingresoYValidacion( tipo, nombreDeCampoACargar, comentario='') :
	'''
	·while flag_repetirValidacion: #sin 'break' o 'continue'
	·flag_ComandoNavegacion_aDevolver:
	 ·Ingreso:''       → flag_ComandoNavegacion_aDevolver:1	 → fuera de la función se puede usar para retroceder 1 niveles o ir a Menú;
	 ·Ingreso:'0'     	→ flag_ComandoNavegacion_aDevolver:0	 → fuera de la función se puede usar para retroceder 2 niveles o ir a Menú;
	 ·Ingreso:'-(etc)' → flag_ComandoNavegacion_aDevolver:-1 → fuera de la función se puede usar para evaluar si se paso un 'Comandos de navegacíon de menu' ('-list', etc), y si no, repetir pedido de ingreso.
	'''
	nombreDeCampoACargar = func_color_rgb(nombreDeCampoACargar, COLOR_RGB_CIAN_1) #nombreDeCampoACargar = color(nombreDeCampoACargar, CIAN, BOLD)
	comentario = func_color_rgb(comentario, COLOR_RGB_GREY_1, None)
	flag_ComandoNavegacion_aDevolver = None
	while True : #←flag_repetirValidacion == True
		flag_repetirValidacion = False
		acum_error_validacion = []
		campoACargar = input(f'\nIngrese "{nombreDeCampoACargar}":\n{comentario}\n{PROMPT}')
		campoACargar = campoACargar.strip()
		#
		#•1) Captura 'Comandos de navegacíon de menu' ('': para volver atras; '-0': para volver a Menú; '-list': Para pre-visualizar lista; etc):
		if campoACargar == "" : #[~] if not s.strip(): #not comprueba si Falsy, strip() devuelve string, y el único String Falsy es "", de modo que es lo mismo
			if input(f'[?] ¿Seguro desea abandonar este proceso y volver atrás? {func_color_rgb('(s/n)',COLOR_RGB_GREY_1,None)}: ') == 's' :
				flag_ComandoNavegacion_aDevolver = 1
				return [flag_ComandoNavegacion_aDevolver, None]
			else :
				#[z]acum_error_validacion.append('·Ingreso inválido: Dato vacío.')
				flag_repetirValidacion = True
			#}
		#}
		elif campoACargar == "-0":
			if input(f'[?] ¿Seguro desea abandonar este proceso y volver a Menú? {func_color_rgb('(s/n)',COLOR_RGB_GREY_1,None)}: ') == 's' :
				flag_ComandoNavegacion_aDevolver = 0
				return [flag_ComandoNavegacion_aDevolver, None]
			else :
				#[z]acum_error_validacion.append('·Ingreso inválido: Dato vacío.')
				flag_repetirValidacion = True
			#}
		#}
		#•2) Validaciones según tipo de dato:
		if not flag_repetirValidacion :
			match( tipo ):
				case 'int':
					if not campoACargar.isdigit(): #Si es decimal también devolverá que no es digito.
						acum_error_validacion.append( str_mensaje_ErrorIngresoNumericoInt )
						flag_repetirValidacion = True
				case 'float':
					if not campoACargar.replace('.','',1).isdigit(): #1ro elimina los '.' (osea, los permite), y al resto lo chequea con isdigit() (0-9).
						acum_error_validacion.append( str_mensaje_ErrorIngresoNumericoReal )
						flag_repetirValidacion = True
				case 'alphanum':
					#•Detecta si se pasó palabra clave con prefijno '-' para uso como 'Comandos de navegacíon de menu' ([Ej] '-list').
					if campoACargar[:1]=='-' :
						campoACargar = campoACargar[1:] #Limpia string quitandole 1er '-'
						if campoACargar == '':
							acum_error_validacion.append('·Ingreso inválido: \'-\'.') #No admite que solo sea '-' ya que luego de filtrado quedaría en '' y sería String vacío.
							flag_repetirValidacion = True
						else:
							flag_ComandoNavegacion_aDevolver = -1 #Devuelve parametro para avisar que el texto debe evaluarse como 'Comandos de navegacíon de menu' y no como dato o contenido.
						#}
					#}
					#•Revisa que el texto: si vino con prefijo '-' haya sido limpiado, o que ya haya venido limpio (sin prefijo).
					if not flag_repetirValidacion:
						#[Global] caracteresAlphanumExtra = ' _.,@'
						#Condiciones:
						#	·a) Es Alfanumerico pero admitiendo algunos caracteres extra.
						#	·b) Además 1er caracter debe ser Alfanumerico estricto, o bien '-' que uso como caracter especial para pasar 'Comandos de navegacíon de menu' ('-0', '-list', etc).
						if not(
							all(c.isalnum() or c in caracteresAlphanumExtra for c in campoACargar)
							and (campoACargar[:1].isalnum() or campoACargar[:1]=='-')
						):
							acum_error_validacion.append( str_mensaje_ErrorIngresoAlfanumerico )
							flag_repetirValidacion = True
						#}					
				case '_':
					print('[x] Error: func_ingresoYValidacion(): Tipo no admitido')	
			#}
		#}
		#•3)
		if not flag_repetirValidacion : #repite if con misma variable, porque que dentro de bloque de if previo puede cambiar/actualizarse el valor de esta.
			return [flag_ComandoNavegacion_aDevolver, campoACargar]
		#•4) Muestra errores y repite bucle.
		#[~]else: #flag_repetirValidacion = algo
		if len(acum_error_validacion) != 0 :
			print(func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ') #Anula '\n' final (default) para que 1er Error salga en misma línea (cuando existe solo 1 queda más prolijo).
			for cadaError in acum_error_validacion: print(cadaError)
			print('Vuelva a intentar')
		#}
		#Si no hay mensaje, solo repite bucle (sería casos en que ingresé '' o '-0' y al pedir confirmación cancelé con !='s').
	#}
#}



#___Comparacion Str___ __________________________________________________

def func_comparacion_2Textos_siExacto_caseInsensitive( texto1, texto2 ):
	flag_coinciden = texto1.strip().lower() == texto2.strip().lower()
	return flag_coinciden
#}

def func_comparacion_2Textos_siIncluido_caseInsensitive( texto1, texto2 ):
	flag_coinciden = texto1.strip().lower() in texto2.strip().lower()
	return flag_coinciden
#}

#def func_busqueda_siExacto_caseInsensitive( conexion, tabla, texto ):
#	'''
#	[Parametros]
#	 ·conexion a DB: donde buscar.
#	 ·texto: (texto de campo nombre).
#
#	'''
#	cursor.execute("SELECT id, nombre FROM "+tabla+" WHERE nombre = ?", (nombre_busqueda,))
#	alumnos = cursor.fetchall()
#	if not alumnos:
#		print(Fore.YELLOW + "[INFO] No se encontraron alumnos	con ese nombre.")
#		return
#	#}
#	print(Fore.GREEN + f"\n=== Alumnos con el nombre '{nombre_busqueda}' ===")
#	for alumno in alumnos:
#		print(Fore.WHITE + f"ID: {alumno[0]}, Nombre: {alumno[1]} {alumno[2]}, Edad: {alumno[3]}, Curso: {alumno[4]}, Email: {alumno[5]}" )
##}

#def func_busqueda_siIncluido_caseInsensitive( texto, lista ):
#	'''
#	[Parametros]
#	 ·texto: String a buscar.
#	 ·lista: Lista donde buscar.
#	_
#	Itera cada registro de 'lista', cada uno corresponde a un Producto con sus propiedades Nombre, Categoría, Precio,
#	en cada iteración, compara el 'texto' ingresado con la propiedad o campo 'Nombre', si hay coincidencia "con alguna parte" del string (no exacta), lo agrega a una Lista de resultado que devolverá.
#	(Case-Insensitive)
#	agrega entero, con su campo Nombre pero tambien sus otros 2 (categoria y precio).
#	[!] Lo que no tendrá será nro ya que aqui se pierde consistencia con los indices originales.
#	'''
#	lista_provisoria = []
#	for indice,producto in enumerate(lista):
#		if func_comparacion_2Textos_siIncluido_caseInsensitive(texto, producto[KEY_NOMBRE]):
#			registro_provisorio = [indice] #indice de registro en su Lista original (Productos)
#			registro_provisorio.extend(producto)
#			#[Notas] registro_provisorio = [indice, /nombre/,/categoria/,/precio/]
#			lista_provisoria.append(registro_provisorio)
#		#}
#	#}
#	return lista_provisoria
##}



#___…___ __________________________________________________




#___Varias - Generales___ __________________________________________________

def func_detieneHastaPulsarEnter( mensaje=None ):
	'''Solo detiene hasta pulsar [Enter].
	'''
	if mensaje == None: mensaje = str_mensaje_detieneHastaEnterVaAMenu
	input('\n'+ func_color_rgb(mensaje,COLOR_RGB_GREY_1,None))	
#}




#___Varias - Puntuales___ __________________________________________________

def inicializa_Lista():
	return []
#}