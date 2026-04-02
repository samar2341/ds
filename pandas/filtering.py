import pandas as pd 
import numpy as np

df = pd.DataFrame({"name": ["sam", "alex", "john"], "marks": [85, 90, 78]})
np.where(df["marks"] > 80)
print(df[df["marks"] > 80])
