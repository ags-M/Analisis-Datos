"""
EJERCICIO PROPUESTO:
Realizar una calculadora de propinas para un restaurante.

El programa debe pedir al usuario tres datos: el monto total de la cuenta,
el porcentaje de propina que quiere dejar (por ejemplo 10, 15 o 20) y la
cantidad de personas que compartieron la mesa. 

Despues debe calcular y mostrar: el monto de la propina en pesos, el total a pagar
(cuenta mas propina), cuanto paga cada persona, y un mensaje segun
la generosidad: si la propina es menor al 10% mostra "Propina justa", si
esta entre 10% y 15% mostra "Buena propina", y si supera el 15%
mostra "Excelente propina". 

Usa f-strings para mostrar los resultados
con dos decimales y el signo $, igual que en el ejemplo. Acordate de
convertir los inputs con float() o int() segun corresponda. Pensá en que
tipo de dato conviene para cada variable (el numero de personas es
entero, los montos son float).

"""
monto_total_cuenta = float(input("Ingresa el monto total de la cuenta: "))
porcentaje_propina = int(input("ingresa el porcentaje de la propina: 10 o 15 o 20: "))
cantidad_personas = int(input("Ingresa el numero de personas que comieron: "))
