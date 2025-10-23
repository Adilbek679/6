import time
import math

num = int(input())
freez = int(input())

time.sleep(freez / 1000)
result = math.sqrt(num)

print(f"Square root of {num} after {freez} milliseconds is {result}")
