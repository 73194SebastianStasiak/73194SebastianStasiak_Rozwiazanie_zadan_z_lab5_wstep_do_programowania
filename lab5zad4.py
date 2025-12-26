import pandas as pd

dane = {
    'id': [1, 2, 3, 4, 5],
    'Imie': ['Anna', 'Jan', 'Katarzyna', 'Tomasz', 'Michał'],
    'Nazwisko': ['Kowalska', 'Nowak', 'Wiśniewska', 'Kaczmarek', 'Zieliński'],
    'Stanowisko': ['Manager', 'Programista', 'Konsultant', 'Programista', 'Manager'],
    'Wiek': [35, 28, 40, 30, 45],
    'Pensja': [8000, 4500, 6000, 5500, 7000]
}

df_dane = pd.DataFrame(dane)
print(df_dane)

najwieksza_wyplata = df_dane[df_dane['Pensja'] > 5000]
print(f'Podpunkt A: Pensja powyżej 5000:\n{najwieksza_wyplata}')

sortowanie = df_dane.sort_values('Wiek')
print(f'Podpunkt B: Posortowany wiek:\n{sortowanie}')

srednie_zarobki = df_dane.groupby('Stanowisko')['Pensja'].mean()
print('Podpunkt C: Srednie zarobki:', srednie_zarobki)

print("Podpunkt D: Stworzyłem przykładową tabelkę z pracownikami którzy awansowali")

awans = {
    'id': [2, 4],
    'Nowe_stanowisko': ['Dyrektor', 'Manager'],
}

df_awans = pd.DataFrame(awans)
polaczona_tabela = pd.merge(df_dane, df_awans, on='id', how='left')
print(df_awans)
print(f'Po połączeniu tabel: \n {polaczona_tabela}')

print('Podpunkt E: Zapisanie pliku do csv')
polaczona_tabela.to_csv('Polaczona_tabela.csv', index=False)