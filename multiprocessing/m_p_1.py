import multiprocessing
import time

def process_job():
    print("Child process: Job started")
    time.sleep(2)
    print("Child process: Job completed")

if __name__ == "__main__":
    process = multiprocessing.Process(
        target=process_job
    )
    process.start()

    print("Main process: I can continue working")

    process.join()

    print("Main process: Child has finished")