import threading
import time
import random

buffer = []
TAM = 10

mutex = threading.Lock()
espacios_vacios = threading.Semaphore(TAM)
panes_listos = threading.Semaphore(0)

def productor():
    for i in range(20):
        pan = f"Pan {i}"

        espacios_vacios.acquire()
        mutex.acquire()

        buffer.append(pan)
        print("Produjo:", pan)

        mutex.release()
        panes_listos.release()

        time.sleep(random.uniform(0.5, 1.5))

def consumidor():
    for _ in range(20):
        panes_listos.acquire()
        mutex.acquire()

        pan = buffer.pop(0)
        print("Consumió:", pan)

        mutex.release()
        espacios_vacios.release()

        time.sleep(random.uniform(0.5, 2))

t1 = threading.Thread(target=productor)
t2 = threading.Thread(target=consumidor)

t1.start()
t2.start()

t1.join()
t2.join()