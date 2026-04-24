import threading
import time
import random

lectores = 0
mutex = threading.Lock()
sem_escritor = threading.Semaphore(1)

producidos = 0
consumidos = 0

def lector(id):
    global lectores

    mutex.acquire()
    lectores += 1
    if lectores == 1:
        sem_escritor.acquire()
    mutex.release()

    print(f"Lector {id} leyendo...")
    time.sleep(random.uniform(1, 2))

    mutex.acquire()
    lectores -= 1
    if lectores == 0:
        sem_escritor.release()
    mutex.release()

def escritor(id):
    sem_escritor.acquire()

    print(f"Escritor {id} escribiendo...")
    time.sleep(random.uniform(1, 3))

    sem_escritor.release()

# Crear hilos
for i in range(5):
    threading.Thread(target=lector, args=(i,)).start()

for i in range(2):
    threading.Thread(target=escritor, args=(i,)).start()

    print("Producidos:", producidos)
print("Consumidos:", consumidos)