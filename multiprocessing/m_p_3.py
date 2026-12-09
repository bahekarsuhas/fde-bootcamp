import time

def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False

    return True

def count_primes(start, end):
    count = 0


    for number in range(start, end):
        if is_prime(number):
            count += 1
    return count