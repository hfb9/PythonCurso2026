
#___Inclusiones___ __________________________________________________
import os

from m_constantes import *              #Constantes Globales. Antes que funciones (pueden requerir estas constantes).
from m_configuracion import *           #Parametros iniciales, Variables Globales, etc.

from m_vista import *                   #Tablas, Cuadros contenedores de texto, Color, etc.
from m_funciones_variasH import *       #Limpia pantalla, etc.



#___LimpiaPantalla___ __________________________________________________
def func_limpiaPantalla():
	os.system("cls" if os.name == "nt" else "clear")
#}



#___Ingreso - Validación___ __________________________________________________

def func_ingresoYValidacion( tipo, str_nombreDeCampoACargar, comentario='') :
	'''
	·while flag_repetirValidacion: #sin 'break' o 'continue'
	·flag_ComandoNavegacion_aDevolver:
	 ·Ingreso:''       → flag_ComandoNavegacion_aDevolver:1	 → fuera de la función se puede usar para retroceder 1 niveles o ir a Menú;
	 ·Ingreso:'0'     	→ flag_ComandoNavegacion_aDevolver:0	 → fuera de la función se puede usar para retroceder 2 niveles o ir a Menú;
	 ·Ingreso:'-(etc)' → flag_ComandoNavegacion_aDevolver:-1 → fuera de la función se puede usar para evaluar si se paso un 'Comandos de navegacíon de menu' ('-list', etc), y si no, repetir pedido de ingreso.
	'''
	str_nombreDeCampoACargar = func_color_rgb(str_nombreDeCampoACargar, COLOR_RGB_CIAN_1) #str_nombreDeCampoACargar = color(str_nombreDeCampoACargar, CIAN, BOLD)
	comentario = func_color_rgb(comentario, COLOR_RGB_GREY_1, None)
	flag_ComandoNavegacion_aDevolver = None
	while True : #←flag_repetirValidacion == True
		flag_repetirValidacion = False
		acum_error_validacion = []
		#campoACargar = input(f'\nIngrese "{str_nombreDeCampoACargar}":\n{comentario}\n{PROMPT}')
		campoACargar = input(f'Ingrese "{str_nombreDeCampoACargar}":\n{comentario}\n{PROMPT}')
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
				case 'real': #real = float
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
					print()
			#}
		#}
		#•3)
		if not flag_repetirValidacion : #repite if con misma variable, porque que dentro de bloque de if previo puede modificar/actualizarse el valor de esta.
			return [flag_ComandoNavegacion_aDevolver, campoACargar]
		#•4) Muestra errores y repite bucle.
		#[~]else: #flag_repetirValidacion = algo
		if len(acum_error_validacion) != 0 :
			print(func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ') #Anula '\n' final (default) para que 1er Error salga en misma línea (cuando existe solo 1 queda más prolijo).
			for cadaError in acum_error_validacion: print(cadaError)
			print('Vuelva a intentar')
			print()
		#}
		#Si no hay mensaje, solo repite bucle (sería casos en que ingresé '' o '-0' y al pedir confirmación cancelé con !='s').
	#}
#}



#___Varias - Generales___ __________________________________________________

def func_detieneHastaPulsarEnter( mensaje=None ):
	'''Solo detiene hasta pulsar [Enter].
	Parametros:
		·mensaje: String. recibe mensaje a mostrar como instrucciones.
			Usualmente usar las constantes:
				·str_mensaje_detieneHastaEnterVaAMenu:      Contiene: str_comentario_bullet + '[Enter] para volver a Menú'
				·str_mensaje_detieneHastaEnterVaAProseguir: Contiene: str_comentario_bullet + '[Enter] para seguir'
	'''
	if mensaje == None:
		mensaje = str_mensaje_detieneHastaEnterVaAProseguir
		#mensaje = str_comentario_bullet + '[Enter] …'
	#}
	input('\n'+ func_color_rgb(mensaje,COLOR_RGB_GREY_1,None))	
#}




#___Varias - Puntuales___ __________________________________________________

