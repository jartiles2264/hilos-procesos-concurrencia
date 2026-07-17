import threading
import time
import random

class Banco:
    def __init__(self, saldo_inicial):
        self.saldo = saldo_inicial
        self.lock = threading.Lock()

    def retirar_sin_lock(self, cantidad, cliente_id):
        print(f"  [Intento] Cliente {cliente_id} intenta retirar ${cantidad} (Saldo actual: ${self.saldo})")
        # Simular lectura del saldo
        temp_saldo = self.saldo
        if temp_saldo >= cantidad:
            # Simular retardo en el procesamiento (aquí ocurre la condición de carrera)
            time.sleep(0.05)
            self.saldo = temp_saldo - cantidad
            print(f"  [ÉXITO] Cliente {cliente_id} retiró ${cantidad}. Nuevo saldo: ${self.saldo}")
            return True
        else:
            print(f"  [RECHAZADO] Cliente {cliente_id} - Fondos insuficientes (Requerido: ${cantidad})")
            return False

    def retirar_con_lock(self, cantidad, cliente_id):
        with self.lock:
            print(f"  [Intento] Cliente {cliente_id} intenta retirar ${cantidad} (Saldo actual: ${self.saldo})")
            if self.saldo >= cantidad:
                # Simular retardo en el procesamiento
                time.sleep(0.05)
                self.saldo -= cantidad
                print(f"  [ÉXITO] Cliente {cliente_id} retiró ${cantidad}. Nuevo saldo: ${self.saldo}")
                return True
            else:
                print(f"  [RECHAZADO] Cliente {cliente_id} - Fondos insuficientes (Requerido: ${cantidad})")
                return False

def simulacion_cliente(banco, cliente_id, retiros, usar_lock):
    for _ in range(retiros):
        cantidad = random.randint(50, 150)
        if usar_lock:
            banco.retirar_con_lock(cantidad, cliente_id)
        else:
            banco.retirar_sin_lock(cantidad, cliente_id)
        time.sleep(random.uniform(0.01, 0.05))

def ejecutar_simulacion(usar_lock, saldo_inicial, num_clientes, retiros_por_cliente):
    banco = Banco(saldo_inicial)
    hilos = []
    
    print(f"\n--- INICIANDO SIMULACIÓN {'CON' if usar_lock else 'SIN'} SINCRONIZACIÓN ---")
    print(f"Saldo inicial: ${saldo_inicial}")
    
    for i in range(num_clientes):
        h = threading.Thread(target=simulacion_cliente, args=(banco, i, retiros_por_cliente, usar_lock))
        hilos.append(h)
        h.start()
        
    for h in hilos:
        h.join()
        
    print(f"Saldo final obtenido: ${banco.saldo}")
    return banco.saldo

if __name__ == '__main__':
    print("==================================================")
    print("SIMULADOR DE CAJEROS AUTOMÁTICOS")
    print("==================================================")
    
    # Configuración de prueba
    SALDO_INICIAL = 500
    NUM_CLIENTES = 4
    RETIROS_POR_CLIENTE = 3
    
    # Caso A: Sin sincronización (Se esperan inconsistencias / saldos negativos)
    # Fijar la semilla para reproducibilidad (opcional, pero ayuda a ver la condición de carrera)
    random.seed(42)
    saldo_final_sin = ejecutar_simulacion(usar_lock=False, 
                                          saldo_inicial=SALDO_INICIAL, 
                                          num_clientes=NUM_CLIENTES, 
                                          retiros_por_cliente=RETIROS_POR_CLIENTE)
    
    print("\nExplicación: Sin sincronización, múltiples hilos leen el mismo saldo inicial antes de restar,")
    print("permitiendo que se retire más dinero del disponible y dejando el saldo en un estado inconsistente (incluso negativo).")
    
    # Caso B: Con sincronización (El saldo nunca debe ser menor que 0 ni inconsistente)
    random.seed(42) # Usar la misma semilla para comparar en igualdad de condiciones
    saldo_final_con = ejecutar_simulacion(usar_lock=True, 
                                          saldo_inicial=SALDO_INICIAL, 
                                          num_clientes=NUM_CLIENTES, 
                                          retiros_por_cliente=RETIROS_POR_CLIENTE)
    
    print("\nExplicación: Con la sincronización del Lock, cada consulta y retiro se realiza de manera atómica.")
    print("Ningún cliente puede retirar dinero si otro está procesando su transacción, garantizando la consistencia del saldo.")
    print("==================================================")