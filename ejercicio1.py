import threading
import multiprocessing
import time

# Variable global que intentaremos modificar
contador = 0

def incrementar_hilo():
    global contador
    for _ in range(100000):
        contador += 1

def incrementar_proceso():
    global contador
    for _ in range(100000):
        contador += 1
    # Mostramos que el proceso hijo sí cambia su copia local
    print(f"  [Proceso Hijo] Mi copia local de 'contador' llegó a: {contador}")

if __name__ == '__main__':
    print("==================================================")
    print("ESCENARIO 1: AISLAMIENTO VS. MEMORIA COMPARTIDA")
    print("==================================================\n")

    # --- CASO 1: HILOS (Memoria Compartida) ---
    contador = 0
    print("--- CASO 1: HILOS (Memoria Compartida) ---")
    print(f"Valor inicial de 'contador': {contador}")
    
    hilo1 = threading.Thread(target=incrementar_hilo)
    hilo2 = threading.Thread(target=incrementar_hilo)
    
    hilo1.start()
    hilo2.start()
    hilo1.join()
    hilo2.join()
    
    print(f"Valor final de 'contador' (Hilos): {contador}")
    print("Análisis: Los hilos comparten la memoria. Ambos modificaron la misma variable global.")
    print("Nota: El resultado puede ser menor a 200,000 debido a una condición de carrera (race condition) sin sincronización.\n")
    
    # --- CASO 2: PROCESOS (Aislamiento de Memoria) ---
    contador = 0
    print("--- CASO 2: PROCESOS (Aislamiento de Memoria) ---")
    print(f"Valor inicial de 'contador': {contador}")
    
    proceso1 = multiprocessing.Process(target=incrementar_proceso)
    proceso2 = multiprocessing.Process(target=incrementar_proceso)
    
    proceso1.start()
    proceso2.start()
    proceso1.join()
    proceso2.join()
    
    print(f"Valor final de 'contador' en Proceso Principal: {contador}")
    print("Análisis: Los procesos se ejecutan en espacios de memoria aislados. Cada proceso hijo modificó su propia copia de 'contador'. La variable global en el proceso principal permaneció en 0.")
    print("==================================================")
