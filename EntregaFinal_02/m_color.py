#___Inclusiones___ __________________________________________________
from m_constantes import *              #Constanes Globales. Antes que funciones (pueden requerir estas constantes).



#___Color___ __________________________________________________

def func_color_rgb( texto, codigoColor=None, estilo=None ) :
	'''
	[Invocación]
		[Ej] print(func_color_rgb("texto", '255;255;0', 1))
	'''
	if codigoColor is None:
		codigoColor = '255;255;255' #BLANCO
	if estilo is not None :
		estilo = str(estilo) + ';'
	else :
		estilo = ''
	#}
	codigoColor = str(codigoColor)
	#Visualización de codigos: print( f"| {COLOR_PREFIJO} | {estilo} | {COLOR_RGB_PREFIJO} | {codigoColor} | {COLOR_SUFIJO} | {texto} | {COLOR_RESET} | " )
	return f"{COLOR_PREFIJO}{estilo}{COLOR_RGB_PREFIJO}{codigoColor}{COLOR_SUFIJO}{texto}{COLOR_RESET}"
#}
