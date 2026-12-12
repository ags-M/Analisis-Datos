SELECT DISTINCT * FROM pacientes; 
#* este DISTINCT permite seleccionar todos los registros de la tabla de pacientes, 
#* pero a diferencia de la sentencia SELECT, esta sentencia permite el filtro de referencias.
#* Ejemplo:si en la tabla pacientes una columna tiene valores duplicados, 
#* el uso de DISTINCT eliminará esos duplicados y solo mostrará valores únicos en el resultado de la consulta. 
#* SI SACO EL * ASTERISCO tenemos:
SELECT DISTINCT nombre FROM pacientes; 
# si hay duplicados en la columna nombre, esta sentencia solo mostrará los nombres únicos de los pacientes. 
