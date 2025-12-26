import pandas as pd

dane = pd.read_csv('demografia.csv', decimal=',', na_values=['NA', 'n/a', 'NaN'])

dane_liczbowe = dane.drop(columns=['KRAJE'])
naj_rok = dane_liczbowe.max().idxmax()

indeks_wiersza = dane[naj_rok].idxmax()

najwiekszy_przyrost = dane.loc[indeks_wiersza, 'KRAJE']
wartosc = dane.loc[indeks_wiersza, naj_rok]

print("Kraj:", najwiekszy_przyrost)
print("Rok:", naj_rok)
print("Wartość:", wartosc)