import threading
import time
Resource1 = threading.Lock()
Resource2 = threading.Lock()
def Thread1():
    with Resource1:
        print("thread 1 acquired res 1")
        time.sleep(1)
        print("thread 1 waiting for res 2")
        with Resource2:
            print("thread 1 acquired res 2")
            time.sleep(1)
            print("Competed")
def Thread2():
    with Resource2:
        print("thread 2 acquired res 2")
        time.sleep(1)
        print("thread 2 waiting for res 1")
    with Resource1:
            print("thread 2 acquired res 1")
            time.sleep(4)
            print("Done")
a = threading.Thread(target=Thread1)
b = threading.Thread(target=Thread2)
a.start()
b.start()
