import numpy as np
import pandas as pd

data = np.loadtxt('input.txt')
s = pd.Series(data).astype(int)
df_counts = s.value_counts().sort_values(ascending=False)
top_n = df_counts.index[:3]

sol = top_n[0] * top_n[1] * top_n[2]
print(f"A ::: {sol}")

bot_n = df_counts.index[-3:]
sol = bot_n[0] * bot_n[1] * bot_n[2]
print(f"B ::: {sol}")
