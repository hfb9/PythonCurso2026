
#_
#┌W0
flag_terminarEjecucion = False
flag_yaNo1erIteracionMenu = False
while not flag_terminarEjecucion:
	#[#Anchor_W0]
	m_funciones_graficosH.func_limpiaPantalla()
	func_header() #Rótulo (autor, fecha, etc)
	func_imprimeMenu( menu )
	#•Sprite
	#_
	menu_opcion_elegida = input('Elija una opción: ')
	menu_opcion_elegida = menu_opcion_elegida.strip()
	match(menu_opcion_elegida):
		case '1': #'1. Agregar producto'
			func_limpiaPantalla()
			#___
			#┌W0_1
			flag_va1nivelAtras = False
			flag_va2nivelesAtras = False
			#[Aca ya no pq el while menu no lo quiero saltar] flag_vaANivelRaiz = False
			while True: #[~] 'do while'
				#[#Anchor_W0_1]
				func_imprimeTituloOpcionActual('1')
				alta_provisorio = [None,None,None] #SubLista - cada Producto antes de cargarse a la Matriz definitiva. | Campos: [0] Nombre; [1] Categoría; [2] Precio.
				#•Ingreso Nombre
				#┌W0_1_1
				flag_va1nivelAtras = False
				flag_va2nivelesAtras = False
				flag_vaANivelRaiz = False
				while True: #[~] 'do while'
					#[#Anchor_W0_1_1]
					flag_ComandoNavegacion, alta_provisorio[KEY_NOMBRE] = func_ingresoYValidacion( 'alphanum', 'Nombre del Producto', str_comentario_vacio_paraAtrasOMenu ) #recibe Lista con 2 elementos.
					if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_3]' (2 niveles atrás)
						#Directo retrocede 2 niveles - Porque aquí no sirve ir atrás solo 1 nivel porque allí se repetíria solicitud de ingreso de mismo campo actual.
						flag_va2nivelesAtras = True;
						break
					elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
						#Repite pedido de ingreso nombre producto.
						flag_vaANivelRaiz = True
						break
					#}
					#_
					#[±]««[ proceso ]»»
					#•Chequea string que comienza con '-' para 'Comandos de navegacíon de menu'.
					elif flag_ComandoNavegacion == -1:
						#aca no se espera 'Comandos de navegacíon de menu'
						print(func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ')
						print( str_mensaje_ErrorIngresoAlfanumerico )
						continue #Error y vuelve a pedir Nombre.
					#}
					#si todas los validaciones previas ok: acepta ingreso y sigue adelante
					#•Valida que el registro no exista (Búsqueda exacta)
					if func_busqueda_siExacto_caseInsensitive( alta_provisorio[KEY_NOMBRE], Productos ):
						print(func_color_rgb('[!] No permitido:', COLOR_RGB_RED_1, BOLD)+' Ese producto ya figura en la lista.')
						print('Vuelva a intentar')
						continue #Repite pedido de nro de orden a eliminar
					#else:
					#si todas los validaciones previas ok: acepta ingreso y sigue adelante
					break #sigue adelante
				#}
				if flag_va1nivelAtras: continue
				if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
				if flag_vaANivelRaiz: break
				#└/W0_1_1
				#
				#•Ingreso Categoría
				flag_ComandoNavegacion, alta_provisorio[KEY_CATEGORIA] = func_ingresoYValidacion( 'alphanum', 'Categoría del Producto', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
				if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
					func_limpiaPantalla()
					continue 
				elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
					flag_vaANivelRaiz = True
					break
				#}
				#•Ingreso Precio
				flag_ComandoNavegacion, alta_provisorio[KEY_PRECIO] = func_ingresoYValidacion( 'int', 'Precio del Producto', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
				if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_1]' (repite mismo while, Repite pedido de ingreso nombre producto)
					func_limpiaPantalla()
					continue 
				elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
					flag_vaANivelRaiz = True
					break
				#}
				#_
				#•Si no hay errores, procesa/limpia los campos ingresados.
				#««[ proceso ]»»
				#Ya aplicados.strip()
				alta_provisorio[KEY_NOMBRE] = alta_provisorio[KEY_NOMBRE].capitalize()
				alta_provisorio[KEY_CATEGORIA] = alta_provisorio[KEY_CATEGORIA].capitalize()
				#•Los carga en Lista definitiva
				#•Crea un registro nuevo, y lo completa a la vez
				Productos.append(alta_provisorio)
				indiceEnQueGenero = len(Productos) - 1
				print(f'\n» {func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Se agregó:') #[x]print(f'\nSe agregó: {alta_provisorio}')
				func_imprime_tablaProductos_header()
				func_imprime_tablaProductos_unRegistro(indiceEnQueGenero,Productos[indiceEnQueGenero])				
			#}
			if flag_va1nivelAtras: continue
			if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
			#[Aca ya no pq el while menu no lo quiero saltar] if flag_vaANivelRaiz: break
			#└/W0_1
		#_
		case '2': #'2. Mostrar productos'
			func_limpiaPantalla()
			func_imprimeTituloOpcionActual('2')
			func_imprime_tablaProductos()
			func_detieneHastaPulsarEnter()
		#_
		case '3': #'3. Buscar producto'
			func_limpiaPantalla()
			if len(Productos) <= 0:
				func_imprimeTituloOpcionActual('3')
				print()
				print(func_color_rgb(str_mensaje_ErrorListaSinProductos, COLOR_RGB_RED_2, None))
				func_detieneHastaPulsarEnter()
			#}
			else:
				#┌W0_2
				flag_va1nivelAtras = False
				flag_va2nivelesAtras = False
				#[Aca ya no pq el while menu no lo quiero saltar] flag_vaANivelRaiz = False
				while True: #[~] 'do while'
					#[#Anchor_W0_2]	
					func_imprimeTituloOpcionActual('3')
					#•Ingreso Nombre
					flag_ComandoNavegacion, busqueda_nombreABuscar = func_ingresoYValidacion( 'alphanum', 'Nombre del Producto', str_comentario_vacio_paraAtrasOMenu )
					if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0]' (1 nivel atrás)(Menú)
						flag_va1nivelAtras = True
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
					#•Si no hay errores, aplica la búsqueda.
					#««[ proceso ]»»
					#Ya aplicados en el Alta: .strip(), capitalize(), etc.
					#(opcional visualizacion)
					func_limpiaPantalla()
					func_imprimeTituloOpcionActual('3')
					#
					print('\n'+'» Lista de Resultados:')
					print( func_color_rgb('Término de Búsqueda: "',COLOR_RGB_GREY_1,None) + func_color_rgb(busqueda_nombreABuscar,COLOR_RGB_ORANGE_2,BOLD) + func_color_rgb('"',COLOR_RGB_GREY_1,None) )
					#•Búsqueda Exacta
					ResultadosDeBusqueda_exacta = func_busqueda_siExacto_caseInsensitive(busqueda_nombreABuscar, Productos) #func_busca(busqueda_nombreABuscar, listaDondeBuscar) #busqueda laxa, da coincidencia si el termino buscado es parte del producto existente.
					print('\n'+func_color_rgb('a)',None,1)+' Búsqueda Exacta '+func_color_rgb('(si Texto es idéntico al Nombre completo de algún producto)(Case-Insensitive)',COLOR_RGB_GREY_1,None)+':')
					if len(ResultadosDeBusqueda_exacta) > 0:
						#•Muestra resultados
						func_busqueda_imprime_tablaProductos_header()
						for registroProv in ResultadosDeBusqueda_exacta:
							#[Notas][!] 'registroProv' tendrá 1 campo mas que Lista 'Productos', y registroProv[0] en esta Lista el registro 0 agrega un id que guarda la posición en la Lista original.
							func_busqueda_imprime_tablaProductos_unRegistro(registroProv)
						#}
					else:
						#•Muestra no hay resultados
						print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan \'exactamente\' con \033[1m"{busqueda_nombreABuscar}"\033[0m',COLOR_RGB_RED_2,None))
					#}
					#•Búsqueda Laxa
					ResultadosDeBusqueda_laxa = func_busqueda_siIncluido_caseInsensitive(busqueda_nombreABuscar, Productos) #func_busca(busqueda_nombreABuscar, listaDondeBuscar) #busqueda exacta, compara el texto ingresado completo con el nombre completo del producto existente.
					print('\n'+func_color_rgb('b)',None,1)+' Búsqueda Laxa '+func_color_rgb('(si Texto existe como \'parte de\' algún Nombre de producto)(Case-Insensitive)',COLOR_RGB_GREY_1,None)+':')
					if len(ResultadosDeBusqueda_laxa) > 0:
						#•Muestra resultados							
						func_busqueda_imprime_tablaProductos_header()
						for registroProv in ResultadosDeBusqueda_laxa:
							func_busqueda_imprime_tablaProductos_unRegistro(registroProv)
						#}
					else:
						#•Muestra no hay resultados
						print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan \'parcialmente\' con \033[1m"{busqueda_nombreABuscar}"\033[0m',COLOR_RGB_RED_2,None))
					#}
				#}
				if flag_va1nivelAtras: continue
				if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
				#[Aca ya no pq el while menu no lo quiero saltar] if flag_vaANivelRaiz: break
				#└/W0_2
			#}
		#_
		case '4': #'4. Eliminar producto'
			func_limpiaPantalla()
			if len(Productos) <= 0:
				func_imprimeTituloOpcionActual('4')
				print()
				print(func_color_rgb(str_mensaje_ErrorListaSinProductos, COLOR_RGB_RED_2, None))
				func_detieneHastaPulsarEnter()
			#}
			else:
				#┌W0_3
				flag_va1nivelAtras = False
				flag_va2nivelesAtras = False
				#[Aca ya no pq el while menu no lo quiero saltar] flag_vaANivelRaiz = False
				while True: #[~] 'do while'
					#[#Anchor_W0_3]
					func_limpiaPantalla()
					#┌W0_3_1
					flag_va1nivelAtras = False
					flag_va2nivelesAtras = False
					flag_vaANivelRaiz = False
					while True: #[~] 'do while'
						#[#Anchor_W0_3_1]
						func_imprimeTituloOpcionActual('4')
						#•Pide Nombre a Buscar para Borrar
						flag_ComandoNavegacion, busqueda_nombreABuscar = func_ingresoYValidacion( 'alphanum', 'Nombre del Producto', str_comentario_vacio_paraAtrasOMenu + str_comentario_separador + str_comentario_guionlist_paraPreverLista )
						#Directo retrocede 2 niveles
						if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_3]' (2 niveles atrás)
							flag_va2nivelesAtras = True
							break
						elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
							#Repite pedido de ingreso nombre producto.
							flag_vaANivelRaiz = True
							break
						#[±]««[ proceso ]»»
						#•Chequea más 'Comandos de navegacíon de menu', srings que fueron ingresados como '-algo', se procesan delovliendo flag_ComandoNavegacion = -1, para avisar que se debe evaluar fuera, y el string lo devuelve sih '-'.
						elif flag_ComandoNavegacion == -1:
							if busqueda_nombreABuscar == 'list': #funcion validadora 'func_ingresoYValidacion()' recibe '-list' devuelve aviso en parametro de flag con valor -1, y limpia el '-' del string devolviendo este limpio en el parámetro de texto. ([Ej] si se ingresa de entrada 'list' sin '-', no interpreta este flag y lo pasa de como string normal saltando este bloque).
								func_imprime_tablaProductos()
								continue #muestra Lista y vuelve a pedir Nombre.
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
					#└W0_3_1
					#_
					#•Búsqueda Laxa:
					print('\n'+'» Lista de Resultados ('+func_color_rgb('Candidatos a Eliminar',None,BOLD)+'):')
					#┌W0_3_2
					flag_va1nivelAtras = False
					flag_va2nivelesAtras = False
					flag_vaANivelRaiz = False
					while True: #[~] 'do while'
						#[#Anchor_W0_3_2]
						#•Muestra Registros coincidentes con el Nombre ingresado:
						ResultadosDeBusqueda_laxa_paraEliminar = func_busqueda_siIncluido_caseInsensitive(busqueda_nombreABuscar, Productos) #func_busca(busqueda_nombreABuscar, listaDondeBuscar) #busqueda exacta, compara el texto ingresado completo con el nombre completo del producto existente.
						print( f'Productos coincidentes con: "'+func_color_rgb(busqueda_nombreABuscar,COLOR_RGB_ORANGE_2,BOLD)+'"'+ '\n\n'+
							func_color_rgb('(Búsqueda Laxa: si Texto existe como \'parte de\' algún Nombre de producto)(Case-Insensitive)',COLOR_RGB_GREY_1,None)
						)
						if len(ResultadosDeBusqueda_laxa_paraEliminar) <= 0:
							#•Muestra no hay resultados:
							print(' '+func_color_rgb(f'[!] No se encontraron productos que coincidan con \033[1m"{busqueda_nombreABuscar}"\033[0m',COLOR_RGB_RED_2,None))
							input('\n'+ func_color_rgb(str_mensaje_detieneHastaEnterVaAProseguir,COLOR_RGB_GREY_1,None))
							flag_va1nivelAtras = True
							break
						#}
						#_
						#•Hay posibles Eliminables:	#if len(ResultadosDeBusqueda_laxa_paraEliminar) > 0:
						func_busqueda_imprime_tablaProductos_header()
						for registroProv in ResultadosDeBusqueda_laxa_paraEliminar:
							func_busqueda_imprime_tablaProductos_unRegistro(registroProv)
						#}
						#•Pide Nro para Elegir cual de los Candidatos encontrados Eliminar:
						#┌W0_3_2_1
						flag_va1nivelAtras = False
						flag_va2nivelesAtras = False
						flag_vaANivelRaiz = False
						while True: #[~] 'do while'
							#[#Anchor_W0_3_2_1]
							print(f'\nConfirme el Registro a eliminar indicando su \'Nro de orden\':')
							flag_ComandoNavegacion, nroOrden = func_ingresoYValidacion( 'int', 'Nro de orden', str_comentario_vacio_paraAtras + ' (Nombre)' + str_comentario_separador + str_comentario_guion0_paraMenuRaiz )
							if flag_ComandoNavegacion == 1: #va a '[#Anchor_W0_3]' (2 niveles atrás)
								#Directo retrocede 2 niveles - Porque aquí no sirve ir atrás solo 1 nivel porque allí Repite impresion de Lista y Solicitud de Nro de orden (registro) a eliminar.
								flag_va2nivelesAtras = True
								break
							elif flag_ComandoNavegacion == 0: #va a '[#Anchor_W0]' (nivel raiz (Menú))
								#Repite pedido de ingreso nombre producto.
								flag_vaANivelRaiz = True
								break
							#}
							#««[ proceso ]»»
							#•Valida si el registro existe
							lista_indice_cadaRegistro = [ int(n[0]) for n in ResultadosDeBusqueda_laxa_paraEliminar ] #Arma Lista con el 1er campo de cada registro de la busqueda, osea, con los nros de orden de los registros coincidentes. se usaran para validar si al elegir uno figura o se eligió uno que no corresponde.
							indice_aEliminar = int(nroOrden) - 1
							if indice_aEliminar not in lista_indice_cadaRegistro: #ambas int
								print(func_color_rgb('[!]', COLOR_RGB_RED_1, BOLD)+' Ese número de registro no corresponde con los pre-seleccionados.')
								print('Vuelva a intentar')
								continue #Repite Solicitud de Nro de orden (registro) a eliminar.
							#else:
							break #Sigue adelante.
						#}
						if flag_va1nivelAtras: continue
						if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
						if flag_vaANivelRaiz: break
						#}
						#└W0_3_2_1
						#_
						#•Elimina:
						registroProv = Productos[indice_aEliminar]
						Productos.pop(indice_aEliminar)
						func_limpiaPantalla()
						func_imprimeTituloOpcionActual('4')
						print(f"\n» {func_color_rgb('[v]',COLOR_RGB_GREEN_1,BOLD)} Se eliminó:")
						func_imprime_tablaProductos_header()
						func_imprime_tablaProductos_unRegistro(indice_aEliminar,registroProv)
						print('\n'+'Lista actualizada:')						
					#}
					if flag_va1nivelAtras: continue
					if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
					if flag_vaANivelRaiz: break
					#└W0_3_2
				#}
				if flag_va1nivelAtras: continue
				if flag_va2nivelesAtras: flag_va2nivelesAtras = False; break
				#[Aca ya no pq el while menu no lo quiero saltar] if flag_vaANivelRaiz: break
				#└/W0_3
			#}
		#_
		case '5': #'5. Cargar' (Load)
			func_imprimeTituloOpcionActual('5')
			print()
			if input('[?] ¿Seguro desea Cargar Datos desde Archivo? ' + func_color_rgb('(se sobreescribirán los Datos actuales)',COLOR_RGB_GREY_1,None) + ' ' + func_color_rgb('(s/n)',COLOR_RGB_GREY_1,None) + ': ').strip() == 's' :
				DatosALeer = archivo_load( ARCHIVO_CON_RUTA )
				#print(str(DatosALeer))
				if DatosALeer is None:
					print(func_color_rgb(f'[x] Lectura no posible',COLOR_RGB_RED_2,None) + ' El Archivo no existe, cree uno desde "Guardar" 1ro')
				else:
					print(func_color_rgb(f'[v] Lectura ok',COLOR_RGB_BLUE_1,None))
					Productos = DatosALeer
				#}
			else:
				print(func_color_rgb(f'[x] Lectura cancelada',COLOR_RGB_RED_2,None))
			#}
			func_detieneHastaPulsarEnter()
		#_
		case '6': #'6. Guardar' (Save)
			func_imprimeTituloOpcionActual('6')
			print()
			if input('[?] ¿Seguro desea Guardar Datos actuales a Archivo? ' + func_color_rgb('(se sobreescribirá el Archivo previo)',COLOR_RGB_GREY_1,None) + ' ' + func_color_rgb('(s/n)',COLOR_RGB_GREY_1,None) + ': ') == 's' :
				archivo_save( ARCHIVO_CON_RUTA, Productos )
				print(func_color_rgb(f'[v] Guardado ok',COLOR_RGB_BLUE_1,None))
			else:
				print(func_color_rgb(f'[x] Guardado cancelado',COLOR_RGB_RED_2,None))
			#}
			func_detieneHastaPulsarEnter()
		#_
		case '7': #'7. Vaciar Lista'
			func_imprimeTituloOpcionActual('7')
			print()
			if input('[?] ¿Seguro desea Vaciar la Lista de Productos? ' + func_color_rgb('(se perderán los datos que no haya Guardado)',COLOR_RGB_GREY_1,None) + ' ' + func_color_rgb('(s/n)',COLOR_RGB_GREY_1,None) + ': ') == 's' :
				Productos = inicializa_Lista()
				print(func_color_rgb(f'[v] Vaciado de Datos ok',COLOR_RGB_BLUE_1,None))
			else:
				print(func_color_rgb(f'[x] Vaciado de Datos cancelado',COLOR_RGB_RED_2,None))
			#}
			func_detieneHastaPulsarEnter()
		#_
		case '0': #'0. Salir'
			func_imprimeTituloOpcionActual('0')
			print()
			if input('[?] ¿Seguro desea Salir del programa? ' + func_color_rgb('(se perderán los datos que no haya Guardado)',COLOR_RGB_GREY_1,None) + ' ' + func_color_rgb('(s/n)',COLOR_RGB_GREY_1,None) + ': ') == 's' :
				#(mensaje se imprime fuera)
				flag_terminarEjecucion = True
				continue
			else:
				print(func_color_rgb(f'[x] Salir cancelado',COLOR_RGB_RED_2,None))
				func_detieneHastaPulsarEnter()
			#}
		#_
		case _:
			if menu_opcion_elegida != '':
				print('\n'+func_color_rgb('[x] Error:', COLOR_RGB_RED_1, BOLD),end=' ')
				print('·Opción invalida, vuelva a intentar.')
				func_detieneHastaPulsarEnter()
			#else: simplemente retoma bucle, sin mensaje de error
			#sigue, y retoma bucle
	#}
	#_
#} /while

#Salto extra para separar de Menú
#print('\n'+'____________________'+'\n')
print(func_color_rgb(f'[v] Ejecución Terminada',COLOR_RGB_BLUE_1,None))
exit()