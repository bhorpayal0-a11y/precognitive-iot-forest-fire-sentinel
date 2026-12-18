import importlib.util
import platform
import sys

print("Python:", sys.version)
print("Platform:", platform.platform())
for module in ("yaml", "paho.mqtt.client", "pytest"):
    root = module.split(".")[0]
    print(f"{module}: {'OK' if importlib.util.find_spec(root) else 'MISSING'}")
