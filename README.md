# Práctica 1: Hilos, Procesos y Concurrencia

Este repositorio contiene las implementaciones de los ejercicios prácticos sobre concurrencia en Python, abordando las diferencias entre hilos y procesos en aislamiento de memoria, eficiencia en tareas I/O-bound y CPU-bound, condiciones de carrera y sincronización.

---

## Estructura del Proyecto

El proyecto está compuesto por los siguientes archivos:

1. **`ejercicio1.py`**: Escenario 1 - Aislamiento vs. Memoria Compartida.
2. **`ejercicio2.py`**: Escenario 2 - Eficiencia en I/O-bound.
3. **`ejercicio3.py`**: Escenario 3 - Eficiencia en CPU-bound (GIL).
4. **`ejercicio4.py`**: Simulador de Cajeros Automáticos (Condiciones de carrera y Locks).
5. **`progressBar.py`**: Barra de progreso concurrente en tiempo real.

---

## Instrucciones de Ejecución

Para ejecutar cada script, asegúrate de tener Python 3 instalado en tu sistema. Ejecuta los siguientes comandos en tu terminal desde el directorio del proyecto:

### 1. Escenario 1: Aislamiento vs. Memoria Compartida
```bash
python ejercicio1.py
```

### 2. Escenario 2: Eficiencia en I/O-bound
```bash
python ejercicio2.py
```

### 3. Escenario 3: Eficiencia en CPU-bound (GIL)
```bash
python ejercicio3.py
```

### 4. Simulador de Cajeros Automáticos
```bash
python ejercicio4.py
```

### 5. Barra de Progreso Concurrente
```bash
python progressBar.py
```

---

## Preguntas de Reflexión y Respuestas

### Escenario 1: Aislamiento vs. Memoria Compartida
* **¿Qué ocurre con el valor de la variable global al modificarla desde múltiples hilos y desde múltiples procesos?**
  * **Con Hilos:** Los hilos comparten el mismo espacio de memoria del proceso principal. Por lo tanto, modifican directamente la misma variable global `contador`. El valor final cambia (y puede presentar inconsistencias o condiciones de carrera si no está sincronizado).
  * **Con Procesos:** Cada proceso se ejecuta en su propia memoria virtual aislada. Cuando se inicia un proceso hijo, recibe una copia por valor del estado actual. Las modificaciones que realiza en la variable global solo ocurren dentro de su propia copia aislada, por lo que el `contador` en el proceso principal se mantiene inalterado (en `0`).

### Escenario 2: Eficiencia en I/O-bound
* **¿Por qué el tiempo total de ejecución con hilos para tareas I/O-bound es de aproximadamente 2 segundos en lugar de 8 segundos?**
  * Porque las tareas I/O-bound pasan la mayor parte del tiempo esperando a que ocurra un evento externo (en este caso, la simulación con `time.sleep(2)`). Durante estas esperas, el Global Interpreter Lock (GIL) de Python es liberado por el hilo en espera, lo que permite que el planificador del sistema operativo ejecute otros hilos concurrentemente. Así, las 4 tareas de 2 segundos de espera se superponen, completándose todas en paralelo en un total de aproximadamente 2 segundos.

### Escenario 3: Eficiencia en CPU-bound (GIL)
* **¿Por qué los procesos son más rápidos que los hilos en tareas de cálculo intensivo (CPU-bound) en Python? ¿Cómo afecta el GIL?**
  * Python utiliza el GIL (Global Interpreter Lock) en su implementación de CPython, el cual impide que múltiples hilos del mismo proceso ejecuten bytecode de Python al mismo tiempo, limitando el uso a un solo núcleo físico de la CPU. En tareas CPU-bound (que requieren cálculos constantes), los hilos terminan ejecutándose secuencialmente (con sobrecosto por cambio de contexto), tardando más tiempo.
  * Por el contrario, los procesos son completamente independientes, cada uno con su propio intérprete de Python y su propio GIL. Esto permite al sistema operativo programar los procesos en diferentes núcleos físicos de la CPU, logrando un verdadero paralelismo multi-núcleo y reduciendo significativamente el tiempo de ejecución.

### Simulador de Cajeros Automáticos (Condición de Carrera y Locks)
* **¿Qué es una condición de carrera (race condition) y cómo la resuelve el mecanismo de Lock?**
  * Una condición de carrera ocurre cuando dos o más hilos acceden a un recurso compartido concurrentemente y el resultado final depende del orden de ejecución y la sincronización entre ellos. En el simulador sin sincronización, varios hilos de clientes leen el mismo saldo antes de actualizarlo, lo que provoca retiros no válidos y saldos negativos o inconsistencias de saldo.
  * Un `Lock` (cerrojo) resuelve esto garantizando la exclusión mutua. Solo el hilo que adquiere el `Lock` puede acceder a la "sección crítica" (donde se valida y descuenta el saldo). Los demás hilos se bloquean a la espera de que el lock sea liberado. Esto asegura que cada transacción sea atómica, impidiendo retiros indebidos.
