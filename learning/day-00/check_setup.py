import sys

import numpy
import pandas
import sklearn

print("Python", sys.version.split()[0])
for lib in (numpy, pandas, sklearn):
    print(lib.__name__, lib.__version__)