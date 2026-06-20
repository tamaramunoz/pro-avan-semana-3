# =====================================================================
# Sistema para Control Seguro de Inventario Librería "Hogwarts"
# =====================================================================

def gestionar_inventario_hogwarts():
    print("====================================================")
    print("    CONTROL DE INVENTARIO LIBRERÍA HOGWARTS     ")
    print("====================================================")
    
    while True:
        try:
            # captura y conversión de las existencias actuales
            entrada_existencia = input("Ingrese la cantidad de libros en existencia: ").strip()
            existencia = int(entrada_existencia)
            
            # validación de consistencia física
            if existencia < 0:
                raise ValueError("La cantidad en existencia no puede ser un número negativo.")
            
            # captura y conversión de las unidades vendidas
            entrada_vendidos = input("Ingrese la cantidad de libros vendidos: ").strip()
            vendidos = int(entrada_vendidos)
            
            # validación de consistencia física
            if vendidos < 0:
                raise ValueError("La cantidad vendida no puede ser un número negativo.")
            
            # validación de reglas de negocio
            if vendidos > existencia:
                raise ValueError("La cantidad vendida no puede exceder la cantidad en inventario.")
            
            # procesamiento si los datos ingresados pasan todas las comprobaciones
            stock_restante = existencia - vendidos
            
            print("\n================ RESUMEN DE CONTROL ================")
            print(f" Cantidad Inicial en Existencia : {existencia} unidades")
            print(f" Cantidad de Libros Vendidos    : {vendidos} unidades")
            print(f"----------------------------------------------------")
            print(f" Stock Actualizado Disponible   : {stock_restante} unidades")
            print("====================================================\n")
            
            # si la operación es exitosa, rompemos el ciclo continuo
            break
            
        except ValueError as error_detectado:
            # captura tanto conversiones de texto inválidas como los lanzamientos de 'raise'
            print(f"\n[ERROR DE VALIDACIÓN] {error_detectado}")
            print("Por favor, vuelva a ingresar los valores correctamente.\n")
            print("----------------------------------------------------")

        except TypeError as error_tipo:
            # captura errores de incompatibilidad de tipos de datos en operaciones
            print(f"\n[ERROR DE TIPO] Ocurrió una operación no permitida entre tipos de datos.")
            print(f"Detalle técnico: {error_tipo}")
            print("Revise que las variables operadas numéricamente sean del mismo tipo.\n")
            print("----------------------------------------------------")    
        
        except KeyboardInterrupt:
            # captura una salida abrupta por comandos de consola (Ctrl + C)
            print("\n\n[AVISO] Ejecución interrumpida por el usuario. Saliendo del sistema...")
            break

if __name__ == "__main__":
    gestionar_inventario_hogwarts()