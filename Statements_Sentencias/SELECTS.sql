#! La SENTENCIA --> SELECT 
#! SELECT es una "palabra reservada, siempre en mayuscula" es una sentencia de seleccion de datos, 
#!que permite consulta informacion de una o varias tablas de la base de datos. 
#! Esta se utiliza para obtener datos de una o varias tablas, 
#!y puede incluir condiciones, ordenamientos y agrupamientos.

SELECT * FROM pacientes; #! con esta sentencia se seleccionan todos los registros de la tabla pacientes, 
                         #! mostrando todas las columnas de la misma.
SELECT nombre, apellido, edad FROM pacientes; 
#! con esta sentencia identificamos las columnas id, nombre, apellido y edad de la tabla paciente, ademas
#! se puede seleccionar en forma individual cada una de las columnas.
