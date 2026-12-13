import threading
import time
def print_1():
    print("start of", threading.current_thread().name)
    time.sleep(1)
    print("end of", threading.current_thread().name)
def print_2():
    time.sleep(5)
    print("start of", threading.current_thread().name)
    time.sleep(3)
    print("end of", threading.current_thread().name)
a = threading.Thread(target=print_1, name="Thread A")
b = threading.Thread(target=print_2, name="Thread B")
a.start()
b.start()
