# %% Preparación | Ejecuta este bloque antes de empezar
# Abre la carpeta de la clase en VS Code. Usa Run Cell o ejecuta el archivo completo.
# Las líneas que empiezan por # son comentarios.
from pathlib import Path
import pandas as pd

archivo = "Relacion_de_proyectos_de_delimitacion_de_zonas_federales_aprobados.csv"
carpeta = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
ruta = carpeta / archivo
if not ruta.exists():
    ruta = Path.cwd() / archivo

# Así respetamos las tildes del archivo y quitamos espacios de los encabezados.
datos = pd.read_csv(ruta, encoding="cp1252")
datos.columns = datos.columns.str.strip()
datos = datos.rename(columns={
    "No.": "numero",
    "Año de elaboración": "anio",
    "OC/DL Titular del proyecto": "titular",
    "Río / Arroyo / Laguna / Presa del proyecto": "cauce",
    "Kilometraje": "km",
})
print("Primera fila del CSV")
print(datos[["numero", "anio", "titular", "cauce", "km"]].head(1))


# %% 1 | Una ficha para el río San Pedro
# Lee la primera fila que aparece arriba. Crea tres variables llamadas
# titular, anio y km con los valores de esa fila. Muestra cada valor y su tipo.
# ¿Qué dato lleva comillas? ¿Cuál admite decimales?
print("\n1 · Una ficha para el río San Pedro")
# Pista · Usa nombre = valor y print(nombre, type(nombre)).

# Escribe aquí tu código.



# %% 2 | ¿Llega a un kilómetro?
# Usa km del ejercicio 1. Calcula la distancia en metros y guárdala en metros.
# Crea es_menor con el resultado de comprobar si km es menor que 1.
# Muestra metros, es_menor y el tipo de es_menor.
print("\n2 · ¿Llega a un kilómetro?")
# Pista · 1 km equivale a 1000 metros. Usa * para multiplicar y < para comparar.

# Escribe aquí tu código.



# %% 3 | ¿Qué tamaño tiene la tabla?
# Muestra el número de filas y columnas de datos. Crea una lista llamada
# columnas con "numero", "anio", "titular" y "km". Muestra solo esas cuatro
# columnas de las primeras cinco filas. ¿Qué mide cada número de shape?
print("\n3 · ¿Qué tamaño tiene la tabla?")
# Pista · Usa tabla.shape sin paréntesis. Prueba tabla[lista].head(5).

# Escribe aquí tu código.



# %% 4 | Todos los registros de un titular
# Usa el valor de titular del ejercicio 1 para buscar en toda la tabla.
# Guarda las filas que coincidan en zona. Muestra las columnas del ejercicio 3
# y cuenta las filas de zona. ¿Los números de registro son consecutivos?
print("\n4 · Todos los registros de un titular")
# Pista · Compara datos["titular"] con titular usando ==. Usa la condición
# entre corchetes para elegir filas. len(tabla) cuenta los registros.

# Escribe aquí tu código.



# %% 5 | ¿Cuántos kilómetros suman?
# Calcula el total y la media de la columna km de zona. Guarda los resultados
# en total_km y media_km. Muéstralos redondeados a dos decimales.
# Explica con tus palabras qué significa la media en este caso.
print("\n5 · ¿Cuántos kilómetros suman?")
# Pista · Selecciona primero zona["km"]. Usa .sum(), .mean() y round(valor, 2).

# Escribe aquí tu código.



# %% 6 | ¿Cuáles superan los 20 km?
# Crea limite_km con valor 20. Dentro de zona, selecciona solo las filas
# que superen ese límite y guárdalas en largos. Muestra numero y km, y cuenta
# los resultados. Escribe un comentario con tu conclusión en una frase.
print("\n6 · ¿Cuáles superan los 20 km?")
# Pista · Repite el filtro del ejercicio 4, esta vez con > y la columna km de zona.
# Para mostrar solo dos columnas puedes usar una lista de dos nombres.

# Escribe aquí tu código.

