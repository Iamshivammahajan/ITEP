from threading import Thread,current_thread
import time
class first(Thread):
    def run(self):
        for i in range(5):
            print(f"Hello : {current_thread().name}")
            time.sleep(1.5)

class second(Thread):
    def run(self):
        for i in range(5):
            print(f"Hello : {current_thread().name}")
            time.sleep(1.3)

class third(Thread):
    def run(self):
        for i in range(5):
            print(f"Hello : {current_thread().name}")
            time.sleep(1.6)

t1 = first()
t1.name = "First Thread"
t2 = second()
t2.name = "Second Thread"
t3 = third()
t3.name = "Third Thread"
t1.start()
t1.join(timeout = 6)
t2.start()
t3.start()
    