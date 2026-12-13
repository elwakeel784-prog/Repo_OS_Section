import threading
import time
resptionist = threading.Semaphore(1)
def examination_room(n):
    print(f"pataient {n+1} waiting for his turn")
    resptionist.acquire()
    print(f"pataient {n+1} is in the room")
    time.sleep(2)
    resptionist.release()
    print(f"pataient {n+1} is out of the room")
for i in range(7):
    patient = threading.Thread(target=examination_room,args=(i,))
    patient.start()
