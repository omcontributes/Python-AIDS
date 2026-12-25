import platform
import psutil

print("Processor : ", platform.processor())
print("Architecture : ", platform.machine())
print("Physical cores :", psutil.cpu_count(logical = False))
print("Logical cores :", psutil.cpu_count(logical = True))

RAM = psutil.virtual_memory()

print("Toatal RAM: ", RAM.total / (1024 ** 3), "GB")

HDD = psutil.disk_usage("/")

print("Total Disk size :", HDD.total / (1024 ** 3), "GB")
print("Used  Disk size :", HDD.used / (1024 ** 3), "GB")
print("Free  Disk size :", HDD.free / (1024 ** 3), "GB")




