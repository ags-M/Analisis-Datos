# ============================================================
# ANÁLISIS DE DATOS - NIVEL INICIAL (Ejercicios 1 al 40)
# UCIN - Unidad de Cuidados Intensivos Neonatales
# ============================================================

# EJERCICIO 01
# Tenés una lista con los pesos (en gramos) de 5 recién nacidos:
# pesos = [2500, 1800, 3200, 1500, 2900]
# Imprimí cada peso usando un bucle for.

# EJERCICIO 02
# Con la misma lista de pesos, calculá e imprimí el peso total
# usando un acumulador.

# EJERCICIO 03
# Calculá el peso promedio de los 5 recién nacidos usando
# el acumulador y len().

# EJERCICIO 04
# Tenés temperaturas axilares de 6 neonatos:
# temps = [36.5, 37.2, 38.1, 36.8, 37.5, 39.0]
# Contá cuántos tienen fiebre (temperatura >= 37.5).

# EJERCICIO 05
# Con la lista de temperaturas, imprimí solo las que
# indican hipotermia (< 36.5).

# EJERCICIO 06
# Frequencias cardíacas de 8 neonatos:
# fc = [140, 120, 160, 135, 155, 128, 145, 170]
# Encontrá la FC máxima y la mínima usando max() y min().

# EJERCICIO 07
# Calculá la FC promedio de los 8 neonatos.

# EJERCICIO 08
# SatO2 de 7 prematuros:
# sat = [92, 88, 95, 90, 85, 93, 91]
# Contá cuántos tienen SatO2 < 90 (hipoxemia leve).

# EJERCICIO 09
# Creá una lista vacía llamada "hipoxemia" y agregá con append()
# solo los valores de SatO2 menores a 90.

# EJERCICIO 10
# Edades gestacionales (semanas) de 10 neonatos:
# eg = [38, 32, 28, 36, 40, 34, 30, 37, 35, 39]
# Contá cuántos son pretérminos (< 37 semanas).

# EJERCICIO 11
# Con la lista eg, creá una lista nueva "pretérminos" con
# solo los valores < 37 usando append().

# EJERCICIO 12
# Pesos de 6 lactantes al nacer:
# pesos = [3100, 2800, 3400, 2950, 3250, 3000]
# Calculá la desviación de cada peso respecto al promedio.

# EJERCICIO 13
# Dosis de cafeína (mg) administradas a 5 neonatos:
# dosis = [20, 40, 20, 60, 40]
# Calculá la dosis total administrada.

# EJERCICIO 14
# Horas de sueño de 7 neonatos en UCIN:
# horas = [18, 20, 16, 22, 19, 21, 17]
# Contá cuántos durmieron más de 19 horas.

# EJERCICIO 15
# Cantidad de pañales cambiados en un día a 6 neonatos:
# pañales = [8, 6, 10, 7, 9, 5]
# Calculá el promedio de pañales por neonato.

# EJERCICIO 16
# Mililitros de leche consumidos por 5 neonatos:
# ml = [60, 45, 80, 30, 70]
# Identificá los que consumieron menos de 50 ml.

# EJERCICIO 17
# Días de internación de 8 neonatos:
# dias = [5, 12, 3, 20, 8, 15, 7, 10]
# Calculá el promedio de días de internación.

# EJERCICIO 18
# Apgar al minuto de 10 neonatos:
# apgar1 = [8, 7, 9, 6, 8, 7, 9, 5, 8, 7]
# Contá cuántos tienen Apgar < 7.

# EJERCICIO 19
# Apgar a los 5 minutos:
# apgar5 = [9, 8, 9, 8, 9, 8, 10, 7, 9, 8]
# Calculá el promedio del Apgar a los 5 minutos.

# EJERCICIO 20
# Talla (cm) de 6 neonatos:
# tallas = [48, 45, 50, 42, 47, 44]
# Encontrá la talla máxima y mínima.

# EJERCICIO 21
# Perímetro cefálico (cm) de 5 neonatos:
# pc = [34, 32, 35, 31, 33]
# Calculá el promedio del perímetro cefálico.

# EJERCICIO 22
# Glucemias (mg/dL) de 7 neonatos:
# gluc = [45, 60, 38, 72, 55, 40, 65]
# Contá cuántos tienen hipoglucemia (< 45 mg/dL).

# EJERCICIO 23
# Bilirrubinas (mg/dL) de 6 neonatos:
# bili = [8, 12, 5, 15, 10, 7]
# Identificá los valores >= 12 (riesgo de fototerapia).

# EJERCICIO 24
# Cantidad de tomas de leche por día en 5 neonatos:
# tomas = [8, 6, 8, 7, 8]
# Calculá el promedio de tomas diarias.

# EJERCICIO 25
# Frecuencia respiratoria de 8 neonatos:
# fr = [45, 50, 40, 60, 55, 48, 52, 42]
# Contá cuántos tienen taquipnea (FR > 50).

# EJERCICIO 26
# Presión arterial sistólica de 6 neonatos:
# pas = [60, 55, 65, 50, 70, 58]
# Calculá la PAS promedio.

# EJERCICIO 27
# Diuresis (ml/kg/h) de 5 neonatos:
# diu = [2, 1.5, 3, 1, 2.5]
# Contá cuántos tienen diuresis < 2 ml/kg/h (oliguria).

# EJERCICIO 28
# Hematocrito (%) de 7 neonatos:
# hto = [45, 50, 42, 55, 48, 40, 52]
# Identificá los valores > 50 (policitemia).

# EJERCICIO 29
# Leucocitos (x10^3/uL) de 6 neonatos:
# leu = [8, 12, 6, 15, 9, 11]
# Contá cuántos tienen leucocitosis (> 12).

# EJERCICIO 30
# PCR (mg/L) de 5 neonatos:
# pcr = [2, 15, 8, 25, 5]
# Identificá los valores > 10 (sospecha de infección).

# EJERCICIO 31
# Días de ventilación mecánica de 6 neonatos:
# vm = [3, 7, 1, 10, 5, 8]
# Calculá el promedio de días de VM.

# EJERCICIO 32
# Días de oxígeno suplementario de 7 neonatos:
# o2 = [2, 5, 1, 8, 4, 6, 3]
# Contá cuántos estuvieron más de 4 días con O2.

# EJERCICIO 33
# Número de ingresos a UCIN por mes (12 meses):
# ingresos = [12, 15, 10, 18, 14, 16, 20, 17, 13, 11, 19, 15]
# Calculá el total de ingresos anuales.

# EJERCICIO 34
# Con la lista de ingresos, calculá el promedio mensual.

# EJERCICIO 35
# Meses con más de 15 ingresos: imprimí cuáles fueron
# (usá un bucle for con if).

# EJERCICIO 36
# Pesos al alta de 5 neonatos (g):
# alta = [3000, 2800, 3200, 2700, 3100]
# Calculá el incremento de peso si al nacer pesaban:
# nacer = [1500, 1400, 1600, 1350, 1550]
# Imprimí la diferencia para cada neonato.

# EJERCICIO 37
# Edades gestacionales al alta (semanas):
# eg_alta = [40, 38, 41, 37, 39]
# eg_nacer = [32, 30, 34, 29, 33]
# Calculá cuántas semanas estuvo internado cada uno
# (diferencia entre eg_alta y eg_nacer).

# EJERCICIO 38
# Número de interconsultas por neonato en 5 casos:
# inter = [3, 5, 2, 6, 4]
# Calculá el promedio de interconsultas.

# EJERCICIO 39
# Horas de fototerapia de 6 neonatos:
# foto = [24, 48, 12, 72, 36, 60]
# Contá cuántos recibieron más de 48 horas.

# EJERCICIO 40
# Calculá el total de horas de fototerapia
# administradas entre los 6 neonatos.