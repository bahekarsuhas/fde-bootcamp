# create our first thread
import threading
import time

def check_service(service_name):
    print(f"Checking {service_name}...")
    time.sleep(2)
    print(f"Service {service_name} is responding")

start = time.perf_counter()
threads = []

services = [
    'Customer API',
    'Payment API',
    'Inventory API'
]

for service in services:
    thread = threading.Thread(
        target=check_service,
        args=(service,)
    )
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()
    
end = time.perf_counter()
print(f"Total time: {end - start:.2f} seconds")


#thread.start()

#thread.join() # wait until the thread finishes.