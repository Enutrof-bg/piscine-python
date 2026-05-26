import time
from datetime import datetime

start = time.time()
second = "{:,}".format(start)
scientific_format = "{:.2e}".format(start)

print("Seconds since January 1, 1970:", end=" ")
print(second, end=" ")
print("or", end=" ")
print(scientific_format, end=" ")
print("in scientific notation", sep='')


date = datetime.now()

print(date.strftime("%b"), end=" ")
print(date.day, end=" ")
print(date.year, sep='')
