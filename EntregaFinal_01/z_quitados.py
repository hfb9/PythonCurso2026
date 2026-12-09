#___Inicializacion___ __________________________________________________

#___…___
#[x][Antiguo]Productos = inicializa_Lista()
					#[x][Antiguo] ↓antes de usar diccionarios
					#KEY_NOMBRE = 0
					#KEY_CATEGORIA = 1
					#KEY_PRECIO = 2


#___Sprite___
#spaceInv_A_est1_matriz = m_funciones_graficosH.func_sringAMatriz( spaceInv_A_est1 )
spaceInv_A_colorRGB = COLOR_RGB_CIAN_1 #sin COLOR_PREFIJO = "\033["; COLOR_SUFIJO = "m"; COLOR_RGB_PREFIJO = '38;2;' COLOR_RESET = COLOR_PREFIJO+"0"+COLOR_SUFIJO 
spaceInv_A_conEstados_matriz = [[],[]]
spaceInv_A_conEstados_matriz[0] = m_funciones_graficosH.func_inicializa_sprite( spaceInv_A_est0 )
spaceInv_A_conEstados_matriz[1] = m_funciones_graficosH.func_inicializa_sprite( spaceInv_A_est1 )
#m_funciones_graficosH.func_imprime_sprite_posYRelativaXAbsoluta( spaceInv_A_conEstados_matriz[0], 4, -4 ) #matriz, mueve_x, mueve_y, color, degradeOscurece.
#m_funciones_graficosH.func_imprime_sprite_posYRelativaXAbsoluta( spaceInv_A_conEstados_matriz[1], 8, -12, spaceInv_A_colorRGB ) #matriz, mueve_x, mueve_y, color, degradeOscurece.
#m_funciones_graficosH.func_imprime_sprite_posYRelativaXAbsoluta( spaceInv_A_conEstados_matriz[1], 8, -12, spaceInv_A_colorRGB, 120 ) #matriz, mueve_x, mueve_y, color, degradeOscurece.
	#[EnProceso]func_imprime_sprite_posAbsoluta( spaceInv_A_conEstados_matriz[0], 0, 5, -5 ) #sprite matriz, estado
#m_funciones_graficosH.func_sprite_anima_2estados( spaceInv_A_conEstados_matriz, 18, -5, .5, 4, spaceInv_A_colorRGB, 180 ) #sprite de 2 estados: matriz, mueve_x, mueve_y, tiempo (segundos), duracion (segundos, 0:infinito), color, degradeOscurece.
					#input('(espera)')
					#exit()

