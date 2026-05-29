import random

#JHOAN ELIS TAFUR VALLEJOS
def crear_y_llenar_matriz_dv(n):
    """
    Crea una matriz de N x N llena de números aleatorios entre 99 y 999
    utilizando el enfoque de Divide y Vencerás (generando filas recursivamente).
    """
    def generar_fila_dv(largo):
        
        if largo == 1:
            return [random.randint(99, 999)]
        
        mitad = largo // 2
        
        return generar_fila_dv(mitad) + generar_fila_dv(largo - mitad)

    def construir_matriz_rec(filas_restantes):
        
        if filas_restantes == 1:
            return [generar_fila_dv(n)]
       
        mitad = filas_restantes // 2
        
        return construir_matriz_rec(mitad) + construir_matriz_rec(filas_restantes - mitad)

    return construir_matriz_rec(n)


def mostrar_matriz(matriz):
    """Muestra la matriz de forma elegante y alineada."""
    print("\n--- Matriz Generada ---")
    for fila in matriz:
        
        print(" ".join(f"{num:3}" for num in fila))
    print("-----------------------\n")


def contar_multiplos_dv(matriz):
    """
    Contamos cuantos números son múltiplos de 5 o 7 usando Divide y Vencerás.
    Dividimos la matriz en sub-filas hasta llegar a elementos individuales.
    """
    
    if not matriz:
        return 0
    
   
    if len(matriz) > 1:
        mitad = len(matriz) // 2
        sub_matriz_izq = matriz[:mitad]
        sub_matriz_der = matriz[mitad:]
        # Conquista y Combinación
        return contar_multiplos_dv(sub_matriz_izq) + contar_multiplos_dv(sub_matriz_der)
    
    
    fila = matriz[0]
    
    def contar_en_fila(sub_fila):
        
        if len(sub_fila) == 1:
            elemento = sub_fila[0]
            if elemento % 5 == 0 or elemento % 7 == 0:
                return 1
            return 0
        
        mitad_f = len(sub_fila) // 2
       
        return contar_en_fila(sub_fila[:mitad_f]) + contar_en_fila(sub_fila[mitad_f:])

    return contar_en_fila(fila)


if __name__ == "__main__":
    try:
        
        n = int(input("Ingrese el número de elementos por lado para la matriz cuadrada (N): "))
        
        if n <= 0:
            print("Por favor, ingrese un número entero mayor a 0.")
        else:
           
            matriz = crear_y_llenar_matriz_dv(n)
            
            
            mostrar_matriz(matriz)
            
            
            total_multiplos = contar_multiplos_dv(matriz)
            print(f"Resultado: Cantidad de números múltiplos de 5 o 7: {total_multiplos}")
            
    except ValueError:
        print("Error: Debe ingresar un número entero válido.")