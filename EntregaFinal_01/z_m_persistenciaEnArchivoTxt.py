#Esto busca 'datos.txt' en la misma carpeta que el '.py'.
from pathlib import Path
import json
BASE = Path(__file__).resolve().parent
#
def archivo_save(archivo, datos):
	with open(archivo, 'w', encoding='utf-8') as f:
		json.dump(datos, f, ensure_ascii=False, indent=2)
	#}
	#[!] Falta que verifique si guardó bien.
#}
def archivo_load(archivo):
	archivo = Path(archivo)
	#print('archivo: '+str(archivo))
	if not archivo.exists() or archivo.stat().st_size == 0:
		#if not archivo.exists(): motivo = 'no existe'
		#elif archivo.stat().st_size == 0: motivo = 'está vacío'
		return None
	#}
	with open(archivo, 'r', encoding='utf-8') as f:
		return json.load(f)
	#}
#}