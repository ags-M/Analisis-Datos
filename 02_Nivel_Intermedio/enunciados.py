# ==========================================================
# 📊 NIVEL INTERMEDIO - ENUNCIADOS DE EJERCICIOS (41 al 80)
# Portafolio de aprendizaje: Alejandro Gustavo Sabatini
# ==========================================================

# --- BLOQUE 6: Filtrado avanzado (Ejercicios 41-50) ---

# Ejercicio 41: Filtrar un DataFrame aplicando múltiples condiciones simultáneas usando el operador AND (&) (ej: Edad > 50 Y Presion > 130).

# Ejercicio 42: Filtrar un DataFrame aplicando múltiples condiciones usando el operador OR (|) (ej: Departamento == 'Cardiología' O Departamento == 'Neonatología').

# Ejercicio 43: Filtrar las filas de un DataFrame donde los valores de una columna específica pertenezcan a una lista dada, utilizando el método .isin().

# Ejercicio 44: Filtrar las filas donde los valores de una columna numérica estén dentro de un rango específico utilizando el método .between().

# Ejercicio 45: Filtrar filas de una columna de texto buscando un patrón o palabra clave específica usando el método .str.contains().

# Ejercicio 46: Filtrar el DataFrame utilizando el método .query() para escribir la condición de filtrado como una cadena de texto más legible.

# Ejercicio 47: Seleccionar y mostrar filas específicas del DataFrame utilizando su posición numérica (índice) con el método .iloc[].

# Ejercicio 48: Filtrar y mostrar únicamente las columnas del DataFrame que sean de un tipo de dato específico (ej: solo columnas numéricas) usando .select_dtypes().

# Ejercicio 49: Crear una variable que almacene una condición booleana (máscara booleana) y utilizarla entre corchetes para filtrar el DataFrame.

# Ejercicio 50: Combinar filtros complejos: filtrar por una condición de texto, luego aplicar un filtro numérico y finalmente seleccionar solo 2 columnas específicas.

# --- BLOQUE 7: Agrupación y agregación (Ejercicios 51-60) ---

# Ejercicio 51: Agrupar un DataFrame por una columna categórica (ej: 'Tipo_Paciente') utilizando el método .groupby().

# Ejercicio 52: Calcular el promedio de una columna numérica (ej: 'Dias_Internacion') para cada grupo creado con .groupby().

# Ejercicio 53: Calcular la suma total de una columna numérica para cada uno de los grupos formados.

# Ejercicio 54: Contar cuántos registros o filas existen en cada grupo utilizando los métodos .count() o .size().

# Ejercicio 55: Calcular múltiples estadísticas a la vez (ej: media, mínimo y máximo) sobre una columna agrupada usando el método .agg().

# Ejercicio 56: Agrupar el DataFrame por dos columnas categóricas simultáneamente (ej: 'Hospital' y 'Turno') para un análisis cruzado.

# Ejercicio 57: Aplicar una función matemática o lógica personalizada a cada grupo utilizando el método .apply().

# Ejercicio 58: Usar .agg() con un diccionario para aplicar funciones diferentes a columnas diferentes en un mismo groupby (ej: promedio a 'Edad', suma a 'Costo').

# Ejercicio 59: Calcular el porcentaje que representa el valor de cada fila respecto al total de su grupo (usando transform o cálculos manuales sobre el groupby).

# Ejercicio 60: Crear una tabla dinámica (pivot table) que cruce filas, columnas y valores numéricos utilizando la función pd.pivot_table().

# --- BLOQUE 8: Transformación de datos (Ejercicios 61-70) ---

# Ejercicio 61: Aplicar una operación matemática a todos los elementos de una columna numérica creando una nueva columna con el resultado usando .apply().

# Ejercicio 62: Crear una nueva columna categórica basada en una condición lógica de otra columna usando la función np.where() (ej: si Edad >= 65 'Adulto Mayor', sino 'Adulto').

# Ejercicio 63: Usar el método .map() con un diccionario para reemplazar o traducir los valores de una columna categórica (ej: cambiar 'M' por 'Masculino').

# Ejercicio 64: Usar el método .replace() para buscar y cambiar múltiples valores específicos por otros nuevos en todo el DataFrame.

# Ejercicio 65: Dividir los valores de una columna numérica continua en categorías o intervalos discretos (bins) utilizando la función pd.cut().

# Ejercicio 66: Dividir los valores de una columna numérica en cuantiles (ej: cuartiles, dividiendo los datos en 4 grupos iguales) usando pd.qcut().

# Ejercicio 67: Normalizar los datos de una columna numérica para que todos sus valores queden en una escala de 0 a 1 (fórmula: (valor - min) / (max - min)).

# Ejercicio 68: Estandarizar los datos de una columna numérica restando la media y dividiendo por el desvío estándar (dejar la media en 0).

# Ejercicio 69: Convertir una columna de variables categóricas en columnas dummy o indicadoras (One-Hot Encoding) usando la función pd.get_dummies().

# Ejercicio 70: Tomar una columna de tipo fecha (datetime) y extraer de ella información para crear nuevas columnas (ej: 'Año', 'Mes', 'Día de la semana').

# --- BLOQUE 9: Fusión de datos (Ejercicios 71-80) ---

# Ejercicio 71: Unir dos DataFrames que comparten una columna clave (ej: 'ID_Paciente') usando .merge() con un Inner Join (solo coinciden).

# Ejercicio 72: Realizar un Left Join (unión izquierda) con .merge() para mantener todos los registros del DataFrame principal, aunque no tengan coincidencia en el segundo.

# Ejercicio 73: Realizar un Right Join (unión derecha) con .merge() para mantener todos los registros del segundo DataFrame.

# Ejercicio 74: Realizar un Outer Join (unión externa) con .merge() para mantener absolutamente todos los registros de ambos DataFrames.

# Ejercicio 75: Concatenar dos DataFrames verticalmente (apilar uno debajo del otro) utilizando la función pd.concat().

# Ejercicio 76: Concatenar dos DataFrames horizontalmente (ponerlos lado a lado como columnas nuevas) usando pd.concat() con el parámetro axis=1.

# Ejercicio 77: Unir dos DataFrames utilizando sus índices (row labels) en lugar de una columna en común, usando el método .join().

# Ejercicio 78: Resolver el conflicto de nombres de columnas duplicadas después de un merge, utilizando el parámetro 'suffixes' para diferenciarlas.

# Ejercicio 79: Leer múltiples archivos CSV desde una carpeta local y fusionarlos todos en un solo DataFrame grande usando un bucle y pd.concat().

# Ejercicio 80: Validar la integridad de los datos después de una fusión, comparando e imprimiendo la cantidad de filas y columnas antes y después del merge.