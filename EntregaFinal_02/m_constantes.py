#___Constantes Globales___ __________________________________________________

#___DB Tabla___
DB_ARCHIVO_NOMBRE = 'inventario.db'
DB_TABLA_NOMBRE =   'productos'

#___Diccionario provisorio Python (y nombre de campos DB)___
KEY_ID          = 'id'
KEY_NOMBRE      = 'nombre'
KEY_DESCRIPCION = 'descripcion'
KEY_CANTIDAD    = 'cantidad'
KEY_PRECIO      = 'precio'
KEY_CATEGORIA   = 'categoria'

#___Color y estilo___
#•Comun
COLOR_PREFIJO = "\033["
COLOR_SUFIJO =  "m"
COLOR_RESET =   COLOR_PREFIJO+"0"+COLOR_SUFIJO
#•Simples
BLANCO = '37'
ROJO =  "31"
CIAN =  "36"
#•RGB
COLOR_RGB_PREFIJO   = '38;2;'
COLOR_RGB_FONDO_PREFIJO  = '48;2;'
#_
COLOR_RGB_YELLOW_1  = '255;255;0'
COLOR_RGB_YELLOW_2  = '255;255;40'
COLOR_RGB_RED_1     = '255;0;0'
COLOR_RGB_RED_2     = '255;140;140'
COLOR_RGB_MAGENTA_1 = '255;0;255'
COLOR_RGB_MAGENTA_2 = '255;140;255'
COLOR_RGB_CIAN_1		= '0;255;255'
COLOR_RGB_CIAN_2		= '200;255;255'
COLOR_RGB_CIAN_3		= '130;180;200'
COLOR_RGB_GREEN_1		= '100;255;100'
COLOR_RGB_ORANGE_1  = '255;165;0'
COLOR_RGB_ORANGE_2  = '255;200;40'
COLOR_RGB_BLUE_1    = '100;100;255'
COLOR_RGB_GREY_1    = '100;100;100' #Para Notas.
COLOR_RGB_GREY_2    = '50;50;50'
COLOR_RGB_BLACK_1   = '0;0;0'
COLOR_RGB_WHITE_1   = '255;255;255'
#•Estilo
BOLD								= '1;'
UNDERLINE						= '4;'
INVERT							= '7;'
NORMAL							= '0;'


#___Strings varios___
#PROMPT_INV = (
#	(COLOR_PREFIJO +        COLOR_RGB_FONDO_PREFIJO + COLOR_RGB_YELLOW_1 + COLOR_SUFIJO) +
#	(COLOR_PREFIJO + BOLD + COLOR_RGB_PREFIJO + COLOR_RGB_GREY_1 + COLOR_SUFIJO) +
#	'>' +
#	COLOR_RESET
#)
PROMPT = (
	(COLOR_PREFIJO + BOLD + COLOR_RGB_PREFIJO + COLOR_RGB_YELLOW_1 + COLOR_SUFIJO) +
	'>' +
	COLOR_RESET
)
#[Uso]: f"{COLOR_PREFIJO}{estilo}{COLOR_RGB_PREFIJO}{codigoColor}{COLOR_SUFIJO}{texto}{COLOR_RESET}"
