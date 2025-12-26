import pandas as pd

dane = pd.read_csv('demografia.csv', na_values=['NA', 'n/a', 'NaN'])

print(dane)