from concurrent.futures import ThreadPoolExecutor
import time

def check_service(service_name):
    print(f"Checking {service_name}....")
    time.sleep(2)
    return f"{service_name}: healthy"