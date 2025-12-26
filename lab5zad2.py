import pandas as pd

dane = pd.read_csv('demografia.csv', na_values=['NA', 'n/a', 'NaN'])

print(dane)

najwiekszy_przyrost = dane['2022'].idxmax(skipna=True)
kraj = dane.loc[najwiekszy_przyrost, 'KRAJE']
wartosc = dane.loc[najwiekszy_przyrost, '2022']

print("Dane kraju z największym przyrostem:")
print(kraj, wartosc)