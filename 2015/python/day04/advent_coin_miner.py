#!/usr/bin/env python3

import hashlib
from multiprocessing import Pool, cpu_count


def find_lowest_hash_number(prefix: str, zeroes: int = 5) -> int:
    target = "0" * zeroes
    number = 0
    while True:
        hash_string = f"{prefix}{number}"
        hash_res = hashlib.md5(hash_string.encode()).hexdigest()
        if hash_res.startswith(target):
            return number
        number += 1


def worker(args):
    prefix, start, step, zeros = args
    target = "0" * zeros
    number = start
    while True:
        # h = hashlib.md5("".join((prefix, str(number))).encode()).hexdigest()
        h = hashlib.md5(f"{prefix}{number}".encode()).hexdigest()
        if h.startswith(target):
            return number
        number += step


def find_lowest_parallel(prefix: str, zeros: int) -> int:
    nproc = cpu_count()
    with Pool(nproc) as pool:
        tasks = [(prefix, i, nproc, zeros) for i in range(nproc)]
        results = pool.map(worker, tasks)
    return min(results)


if __name__ == "__main__":
    input_string = "bgvyzdsv"
    print(f"Lowest hash number 5 zeroes: {find_lowest_hash_number(input_string)}")
    print(f"Lowest hash number 6 zeroes: {find_lowest_hash_number(input_string, 6)}")
    # print(f"Lowest hash number 5 zeroes: {find_lowest_parallel(input_string, 5)}")
    # print(f"Lowest hash number 6 zeroes: {find_lowest_parallel(input_string, 6)}")
