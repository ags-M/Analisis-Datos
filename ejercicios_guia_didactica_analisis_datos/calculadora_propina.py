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
# === CALCULADORA DE PROPINAS ===

# 1. ENTRADA
monto_cuenta = float(input("Ingresá el monto total de la cuenta: $"))
porcentaje = int(input("Elegí el porcentaje de propina (10, 15 o 20): "))
personas = int(input("Ingresá la cantidad de personas: "))

# 2. PROCESAMIENTO
monto_propina = monto_cuenta * (porcentaje / 100)
total_pagar = monto_cuenta + monto_propina
pago_persona = total_pagar / personas

# 3. SALIDA
print(f"\n📋 RESUMEN DE LA MESA:")
print(f"   Propina:          ${monto_propina:.2f}")
print(f"   Total a pagar:    ${total_pagar:.2f}")
print(f"   Pago por persona: ${pago_persona:.2f}")

# 4. EVALUACIÓN DE GENEROSIDAD
print("\n💬 Evaluación:")
if porcentaje < 10:
    print("   → Propina justa")
elif porcentaje <= 15:
    print("   → Buena propina")
else:
    print("   → ¡Excelente propina!")

