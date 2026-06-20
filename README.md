# Programación Avanzada - Semana 3

Este repositorio contiene la solución práctica para la **Semana 3** de la asignatura **Programación Avanzada**. El objetivo de esta semana fue examinar e implementar el manejo de excepciones asociadas a distintos tipos de errores en el lenguaje de programación Python, utilizando estructuras múltiples de invocación para construir software seguro, estable y tolerante a fallas.

## Conceptos Técnicos Aplicados

1. **Estructura de Control de Excepciones (`try - except`):** Uso de bloques de monitoreo para encapsular líneas de código propensas a fallas (como la captura y conversión de datos numéricos con `int(input())`), evitando que el programa se detenga de forma abrupta con errores genéricos del sistema.
2. **Invocación Deliberada de Excepciones (`raise`):** Empleo de la palabra clave `raise` para lanzar manualmente excepciones de tipo `ValueError` al detectar violaciones en las reglas de negocio, tales como el ingreso de saldos negativos o intentos de registrar ventas que superen las existencias físicas de la librería "Hogwarts".
3. **Manejo de Múltiples Excepciones:** Implementación de bloques `except` específicos para capturar y mitigar de forma separada errores nativos de conversión de datos (`ValueError`) e interrupciones forzadas del script por comandos de consola (`KeyboardInterrupt`).
4. **Persistencia del Flujo mediante Ciclos:** Uso de un bucle continuo (`while True`) combinado con un quiebre de ciclo condicionado (`break`), garantizando que ante un error en la entrada de datos, el usuario sea notificado y tenga la posibilidad de reingresar los valores de inmediato sin reiniciar la aplicación.

## Tecnologías utilizadas

- Python

## Desarrollado por:

- Tamara Muñoz
