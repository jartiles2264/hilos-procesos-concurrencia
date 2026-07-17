import threading
import time
import sys

progreso_actual = 0
total_trabajo = 100
lock = threading.Lock()

def realizar_tarea_con_hilo():
    global progreso_actual
    
    for _ in range(total_trabajo):
        time.sleep(0.05) 

        with lock: 
            progreso_actual += 1

hilo = threading.Thread(target=realizar_tarea_con_hilo)
hilo.start()

print("Iniciando tarea...")

while True:
    with lock:
        actual = progreso_actual
        
    bloques = int((actual / total_trabajo) * 20)
    barra = '#' * bloques + '-' * (20 - bloques)
    
    sys.stdout.write(f'\rProgreso: [{barra}] {actual}%')
    sys.stdout.flush()
    
    if actual >= total_trabajo:
        break
        
    time.sleep(0.1)

hilo.join()
print("\n¡Actividad completada exitosamente!")