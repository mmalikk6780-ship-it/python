import platform
import os

print("--- Details Of System ---")
print("OS Name:", platform.system())
print("OS Version:", platform.version())
print("Processor:", platform.processor())
print("Logged in User:", os.getlogin())
print("GitHub connection successful!")ss