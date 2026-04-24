import threading
import time
import random

semaforo = threading.Semaphore(3)
max_uso = 0
lock = threading.Lock()

def atleta(id):
    print(f"Atleta {id} esperando...")
    
    semaforo.acquire()
    print(f"Atleta {id} usando máquina")

    time.sleep(random.uniform(1, 3))

    print(f"Atleta {id} terminó")
    semaforo.release()

hilos = []

for i in range(8):
    t = threading.Thread(target=atleta, args=(i,))
    hilos.append(t)
    t.start()

for t in hilos:
    t.join()
    en_uso = 0



def atleta(id):
    global en_uso, max_uso

    semaforo.acquire()

    with lock:
        en_uso += 1
        max_uso = max(max_uso, en_uso)

    # uso

    with lock:
        en_uso -= 1

    semaforo.release()
    print("Máximo en uso:", max_uso)