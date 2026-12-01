# ==========================================================
# 📊 NIVEL INICIAL - ENUNCIADOS DE EJERCICIOS (1 al 40)
# Portafolio de aprendizaje: Alejandro Gustavo Sabatini
# ==========================================================

# --- BLOQUE 1: Preparación del entorno (Ejercicios 1-5) ---

# Ejercicio 01: Verificar que Python y Pandas funcionen correctamente importando la librería y mostrando su versión en pantalla.

# Ejercicio 02: Crear un DataFrame manual simple a partir de un diccionario de Python con datos clínicos (ej: Paciente, Edad, Presion_Arterial) y mostrarlo.

# Ejercicio 03: Crear un script "Hola Mundo" que imprima un mensaje de bienvenida personalizado y la fecha actual usando la librería 'datetime'.

# Ejercicio 04: Importar las librerías 'pandas' y 'matplotlib', y crear variables para almacenar sus nombres y versiones, luego imprimirlas.

# Ejercicio 05: Crear una lista de Python con 5 nombres de medicamentos y convertirla en una Serie de Pandas, luego mostrarla.

# --- BLOQUE 2: Cargar y explorar datos (Ejercicios 6-15) ---

# Ejercicio 06: Leer un archivo CSV básico (puedes crear uno de prueba con datos de pacientes) usando Pandas y guardarlo en una variable llamada 'df'.

# Ejercicio 07: Usar el método .head() para mostrar únicamente las primeras 5 filas del DataFrame cargado.

# Ejercicio 08: Usar el método .tail() para mostrar las últimas 3 filas del DataFrame y verificar el final de los datos.

# Ejercicio 09: Usar el método .info() para obtener un resumen general del DataFrame (tipos de datos, valores no nulos, memoria usada).

# Ejercicio 10: Usar el método .describe() para obtener estadísticas descriptivas (media, desvío estándar, min, max) de las columnas numéricas.

# Ejercicio 11: Acceder al atributo .columns para imprimir en pantalla los nombres de todas las columnas del DataFrame.

# Ejercicio 12: Acceder al atributo .shape para imprimir la cantidad de filas y columnas que tiene el DataFrame.

# Ejercicio 13: Seleccionar y mostrar en pantalla una única columna específica del DataFrame (ej: solo la columna 'Edad').

# Ejercicio 14: Seleccionar y mostrar múltiples columnas a la vez (ej: 'Paciente' y 'Presion_Arterial') pasando una lista de nombres.

# Ejercicio 15: Renombrar las columnas del DataFrame usando el método .rename() para cambiar nombres en inglés a español (ej: 'Age' a 'Edad').

# --- BLOQUE 3: Limpieza básica (Ejercicios 16-25) ---

# Ejercicio 16: Usar el método .isnull() para detectar y mostrar en pantalla cuáles valores del DataFrame son nulos (True/False).

# Ejercicio 17: Usar .isnull().sum() para contar cuántos valores nulos hay en cada columna del DataFrame.

# Ejercicio 18: Usar el método .dropna() para eliminar todas las filas que contengan al menos un valor nulo.

# Ejercicio 19: Usar el método .fillna() para rellenar los valores nulos de una columna numérica con un valor fijo (ej: 0).

# Ejercicio 20: Calcular la media (promedio) de una columna numérica y usarla para rellenar sus valores nulos con .fillna().

# Ejercicio 21: Calcular la mediana de una columna numérica y usarla para rellenar sus valores nulos con .fillna().

# Ejercicio 22: Identificar y eliminar columnas duplicadas en un DataFrame usando el método .T.drop_duplicates().T.

# Ejercicio 23: Usar el método .drop_duplicates() para eliminar filas que estén completamente duplicadas en el DataFrame.

# Ejercicio 24: Cambiar el tipo de dato de una columna (ej: de 'object' a 'int' o 'float') usando el método .astype().

# Ejercicio 25: Convertir una columna de texto que representa fechas (ej: '2023-01-01') a formato datetime real usando pd.to_datetime().

# --- BLOQUE 4: Operaciones simples (Ejercicios 26-35) ---

# Ejercicio 26: Calcular el promedio de una columna numérica (ej: 'Frecuencia_Cardiaca') usando el método .mean() e imprimirlo.

# Ejercicio 27: Calcular la suma total de una columna numérica (ej: 'Horas_Sueno') usando el método .sum().

# Ejercicio 28: Calcular e imprimir el valor máximo y mínimo de una columna numérica usando .max() y .min().

# Ejercicio 29: Usar el método .nunique() para contar cuántos valores únicos (sin repetir) hay en una columna categórica (ej: 'Genero').

# Ejercicio 30: Usar el método .value_counts() para contar la frecuencia de cada valor en una columna categórica.

# Ejercicio 31: Filtrar el DataFrame para mostrar solo las filas donde una columna numérica cumpla una condición (ej: Edad > 50).

# Ejercicio 32: Filtrar el DataFrame para mostrar solo las filas donde una columna de texto sea igual a un valor específico (ej: Genero == 'F').

# Ejercicio 33: Crear una columna nueva en el DataFrame que sea el resultado de una operación matemática entre dos columnas existentes (ej: IMC = Peso / Altura**2).

# Ejercicio 34: Ordenar el DataFrame de forma ascendente (de menor a mayor) basándose en los valores de una columna numérica usando .sort_values().

# Ejercicio 35: Ordenar el DataFrame de forma descendente (de mayor a menor) basándose en una columna numérica, usando el parámetro ascending=False.

# --- BLOQUE 5: Visualización básica (Ejercicios 36-40) ---

# Ejercicio 36: Crear un gráfico de barras simple usando Matplotlib que muestre la frecuencia de una variable categórica.

# Ejercicio 37: Crear un gráfico de línea simple que muestre la evolución de una variable numérica a lo largo de un índice.

# Ejercicio 38: Crear un gráfico de dispersión (scatter plot) para ver la relación entre dos variables numéricas (ej: Edad vs Presion).

# Ejercicio 39: Personalizar un gráfico de Matplotlib agregándole un título principal, etiquetas para el eje X y el eje Y.

# Ejercicio 40: Generar un gráfico con Matplotlib y guardarlo automáticamente como una imagen en formato PNG en la carpeta del proyecto usando plt.savefig().