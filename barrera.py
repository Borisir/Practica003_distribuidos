import threading
import time
import random

N = 5
contador = 0
mutex = threading.Lock()
condicion = threading.Condition(mutex)

def proceso(id):
    global contador

    print(f"Hilo {id} fase 1")
    time.sleep(random.uniform(1, 3))

    with condicion:
        contador += 1
        if contador == N:
            condicion.notify_all()
        else:
            while contador < N:
                condicion.wait()

    print(f"Hilo {id} fase 2")

hilos = []

for i in range(N):
    t = threading.Thread(target=proceso, args=(i,))
    hilos.append(t)
    t.start()

for t in hilos:
    t.join()
    
