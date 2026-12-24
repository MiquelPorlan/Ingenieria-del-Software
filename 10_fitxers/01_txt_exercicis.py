###
# EXERCICIS - Fitxers TXT
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###

# Exercici 1 - Bàsic - Desar un missatge
# Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
# Escriu tot el missatge amb mode w i recupera'l amb read().
# Entrada de prova, "Sensor de tensió actiu\n".
# llegir_missatge ha de retornar el mateix text amb el salt final.
# Cas límit, el missatge "" es recupera com "".
missatge_inicial = "Sensor de tensió actiu\n"

from pathlib import Path
from tempfile import TemporaryDirectory

def desar_missatge(ruta, missatge):
    """Substitueix el contingut pel missatge rebut."""
    with open(ruta, "w", encoding="utf-8") as fitxer:
        fitxer.write(missatge)


def llegir_missatge(ruta):
    """Retorna tot el text, incloent-hi els salts de línia."""
    with open(ruta, "r", encoding="utf-8") as fitxer:
        return fitxer.read()

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "prova.txt"
    desar_missatge(ruta, "Sensor de tensió actiu\n")
    print(llegir_missatge(ruta))
    desar_missatge(ruta, "")
    print(repr(llegir_missatge(ruta)))  
        
# Exercici 2 - Bàsic - Comptar lectures
# Implementa comptar_lectures(ruta). Compta les línies que no queden buides
# després d'aplicar strip(), sense convertir-les a nombres.
# Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
# Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.
contingut_registre = "20.0\n\n21.5\n   \n"

from pathlib import Path
from tempfile import TemporaryDirectory

def comptar_lectures(ruta):
    contador = 0
    try:
        with open(ruta, 'r') as file:
            for linia in file:
                if linia.strip():
                    contador += 1
    except FileNotFoundError:
        return 0
    return contador

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "prova.txt"
    c = comptar_lectures(ruta)
    print(c)
    with open(ruta,'w') as file:
        file.write(contingut_registre)
    c = comptar_lectures(ruta)
    print(c)
    
# Exercici 3 - Intermedi - Recuperar valors vàlids
# Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
# Si una línia genera ValueError, ignora-la i continua amb la següent.
# El contracte d'aquest exercici només inclou decimals finits o text invàlid.
# Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
# Cas límit, totes les línies invàlides o buides han de retornar [].
contingut_amb_error = "20.0\nerror\n\n22.0\n"

from pathlib import Path
from tempfile import TemporaryDirectory

def llegir_valides(ruta):
    valors = []
    with open(ruta,'r') as file:
        for i in file:
            if i.strip():
                try:
                    valors.append(float(i))
                except ValueError:
                    pass
    return valors

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "prova.txt"
    with open(ruta,'w') as file:
        file.write(contingut_amb_error)
    print(llegir_valides(ruta)) 

    with open(ruta,'w') as file:
        file.write("error\n\n   \n")
    print(llegir_valides(ruta))  

# Exercici 4 - Repte opcional - Registre acumulatiu
# Implementa afegir_esdeveniment(ruta, missatge) amb mode a.
# Cada crida afegeix el missatge i un salt de línia.
# Precondició, el missatge rebut no conté salts de línia.
# Amb un fitxer inicialment absent i les crides amb "Inici" i "Aturada",
# la lectura completa ha de donar "Inici\nAturada\n".
# Repetir "Inici" ha d'afegir una tercera línia, conservant les dues anteriors.
print('Ej4')
esdeveniments = ["Inici", "Aturada"]

from pathlib import Path
from tempfile import TemporaryDirectory

def afegir_esdeveniment(ruta, missatge):
    with open(ruta,'a') as file:
        file.write(missatge + "\n")

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "registre.txt"
    for i in esdeveniments:
        afegir_esdeveniment(ruta, i)
    with open(ruta,'r') as file:
        print(repr(file.read())) 

    afegir_esdeveniment(ruta, "Inici")
    with open(ruta,'r') as file:
        print(repr(file.read()))  

# Exercici 5 - Intermedi - Filtrar temperatures
# Implementa filtrar_temperatures(ruta_origen, ruta_desti, llindar).
# Llegeix les temperatures de ruta_origen i desa a ruta_desti només les que
# siguin iguals o superiors al llindar, una per línia i amb un decimal.
# Entrada, "18.5\n25.7\n27.3\n20.5\n" i llindar 25.0.
# La lectura del fitxer de destí ha de donar [25.7, 27.3].
# Si cap temperatura supera el llindar, el fitxer de destí ha d'existir buit.
print('Ej5')
temperatures_per_filtrar = "18.5\n25.7\n27.3\n20.5\n"
llindar_temperatures = 25.0

from pathlib import Path
from tempfile import TemporaryDirectory

def filtrar_temperatures(ruta_origen, ruta_desti, llindar):
    with open(ruta_origen,'r') as origen, open(ruta_desti,'w') as file:
        for i in origen:
            temperatura = float(i)
            if temperatura >= llindar:
                file.write(f"{temperatura:.1f}\n")

with TemporaryDirectory() as carpeta:
    ruta_origen = Path(carpeta) / "temperatures.txt"
    ruta_desti = Path(carpeta) / "filtrades.txt"
    with open(ruta_origen,'w') as file:
        file.write(temperatures_per_filtrar)
    filtrar_temperatures(ruta_origen, ruta_desti, llindar_temperatures)
    with open(ruta_desti,'r') as file:
        print([float(i) for i in file]) 

# Exercici 6 - Intermedi - Crear un resum d'un fitxer
# Implementa crear_resum(ruta_origen, ruta_resum).
# Llegeix temperatures i escriu un resum amb aquest format exacte:
# "Nombre de lectures: 4\nMínima: 18.5 °C\nMàxima: 27.3 °C\nMitjana: 23.0 °C\n"
# Entrada, "18.5\n25.7\n27.3\n20.5\n". Arrodoneix la mitjana a un decimal.
# El fitxer buit ha de produir només:
# "Nombre de lectures: 0\nNo hi ha dades per resumir.\n"
print('Ej6')
contingut_temperatures = "18.5\n25.7\n27.3\n20.5\n"

from pathlib import Path
from tempfile import TemporaryDirectory

def crear_resum(ruta_origen, ruta_resum):
    temperatures = []
    with open(ruta_origen,'r') as file:
        for i in file:
            if i.strip():
                temperatures.append(float(i))

    with open(ruta_resum,'w',encoding='utf-8') as file:
        file.write(f"Nombre de lectures: {len(temperatures)}\n")
        if temperatures:
            mitjana = sum(temperatures) / len(temperatures)
            file.write(f"Mínima: {min(temperatures):.1f} ºC\n")
            file.write(f"Màxima: {max(temperatures):.1f} ºC\n")
            file.write(f"Mitjana: {mitjana:.1f} ºC\n")
        else:
            file.write("No hi ha dades per resumir.\n")

with TemporaryDirectory() as carpeta:
    ruta_origen = Path(carpeta) / "temperatures.txt"
    ruta_resum = Path(carpeta) / "resum.txt"
    for contingut in [contingut_temperatures, ""]:
        with open(ruta_origen,'w') as file:
            file.write(contingut)
        crear_resum(ruta_origen, ruta_resum)
        with open(ruta_resum,'r',encoding='utf-8') as file:
            print(file.read())