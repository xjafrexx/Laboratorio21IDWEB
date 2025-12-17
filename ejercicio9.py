import threading
import asyncio
import multiprocessing
import time
import random

def consultar_bd(id_consulta):
    tiempo = random.uniform(1, 5)
    print(f"Consulta {id_consulta} iniciada")
    time.sleep(tiempo)
    print(f"Consulta {id_consulta} finalizada ({tiempo:.2f}s)")

def con_hilos():
    print("\nUSANDO HILOS")
    inicio = time.time()
    hilos = []
    
    for i in range(1, 4):
        h = threading.Thread(target=consultar_bd, args=(i,))
        h.start()
        hilos.append(h)
    
    for h in hilos:
        h.join()
    
    total = time.time() - inicio
    print(f"Tiempo total con hilos: {total:.2f}s")

async def consultar_bd_async(id_consulta):
    tiempo = random.uniform(1, 5)
    print(f"Consulta {id_consulta} iniciada")
    await asyncio.sleep(tiempo)
    print(f"Consulta {id_consulta} finalizada ({tiempo:.2f}s)")

async def con_asyncio():
    print("\nUSANDO ASYNCIO")
    inicio = time.time()
    
    await asyncio.gather(
        consultar_bd_async(1),
        consultar_bd_async(2),
        consultar_bd_async(3)
    )
    
    total = time.time() - inicio
    print(f"Tiempo total con asyncio: {total:.2f}s")

def con_procesos():
    print("\nUSANDO PROCESOS")
    inicio = time.time()
    procesos = []
    
    for i in range(1, 4):
        p = multiprocessing.Process(target=consultar_bd, args=(i,))
        p.start()
        procesos.append(p)
    
    for p in procesos:
        p.join()
    
    total = time.time() - inicio
    print(f"Tiempo total con procesos: {total:.2f}s")

if __name__ == "__main__":
    con_hilos()
    asyncio.run(con_asyncio())
    con_procesos()