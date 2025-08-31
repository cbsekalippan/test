import time
import random

def measure_time(my_function):
    def wrapper(*args,**kwargs):
        start=time.time()
        generator=my_function(*args,**kwargs)
        try:
         for i in generator:
             yield i
        finally: 
          end=time.time()
          print(f"{end-start:.4f}seconds") 
    return wrapper
    
@measure_time
def data_stream(count):
       for i in range(count): 
          time.sleep(0.2)
          yield random.randint(1,100)

print("streaming")
for number in data_stream(5):
    print(number,end=" ")
      
