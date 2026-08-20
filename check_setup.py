import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
print("my rollno is 25ec01040")
print("Python :", sys.version.split()[0])
print("numpy :", np.__version__)
print("pandas :", pd.__version__)
print("matplotlib:", matplotlib.__version__)
print("hi 25EC01040")
# a one-line smoke test of the plotting back-end
plt.plot([0, 1, 2, 3], [0, 1, 4, 9], marker="o")
plt.title("If you can see this window, the setup works")
plt.xlabel("x - main"); plt.ylabel("x squared")
plt.grid(True)
plt.show()