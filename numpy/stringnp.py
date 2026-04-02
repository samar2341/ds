import numpy as np

names = np.array(["sam", "alex"])

print(np.char.upper(names))
print(np.char.add(names, "_user"))

print(np.char.split(names, "_"))

print(np.char.join("_", names))

print(np.char.replace(names, "a", "A"))

print(np.char.center(names, 20, "_"))

print(np.char.ljust(names, 20, "_"))

print(np.char.rjust(names, 20, "_"))