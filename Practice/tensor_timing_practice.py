import time
import torch
import pandas as pd
import numpy as np
# ----- Dictionary Comprehensions ----- #
prices = {"apple": 2, "banana": 1, "cherry": 5}
doubled = {k: v* 2 for k, v in prices.items()}
print ("Original:", prices)
print ("Doubled:", doubled)
tripled = {k: v*3 for k, v in prices.items()}

# ----- Timing Code ----- #
start = time.perf_counter()
total = 0
for i in range(1_000_000):
    total += i
elapsed = time.perf_counter() - start

print ("Sum:", total)
print ("Elapsed seconds:", elapsed)
print ("Seconds per Iteration:", elapsed / 5_000_000)

# ----- Nested Loops ----- #
for size in ["small", "large"]:
    print("---Testing", size, "---")
    iter = 0
    for item in ["a", "b", "c"]:
        print (size, item)
        iter = iter + 1
        print ("Number of iterations:", iter)

