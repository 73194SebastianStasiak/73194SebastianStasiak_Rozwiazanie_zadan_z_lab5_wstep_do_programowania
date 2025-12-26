import pandas as pd

dane = {
    'Numer_albumu': [71394, 71395, 71396, 71397, 71398],
    'Imie': ['Sebastian', 'Artur', 'Damian', 'Mikołaj', 'Adam'],
    'Nazwisko': ['Stasiak', 'Kowalski', 'Malinowski', 'Mikołaczyk', 'Miły'],
    'Ocena_z_kolokwium': [5, 4, 3, 2, 2],
    'Wiek': [ 20, 26, 22, 25, 28],
}

df_dane = pd.DataFrame(dane)
print(df_dane)

ocena_wieksza_od_4 = df_dane[df_dane['Ocena_z_kolokwium'] > 4]
print(f'Podpunkt A: Studenci którzy zdobyli oceny większe od 4: \n {ocena_wieksza_od_4}')

posortowani_studenci = df_dane.sort_values('Wiek')
print(f'Podpunkt B: Studenci posortowani według wieku: \n {posortowani_studenci}')

zgrupowani = df_dane.groupby('Ocena_z_kolokwium')['Wiek'].mean()
print(f'Podpunkt C: Studenci zgrupowani według oceny i średnia wieku: \n {zgrupowani}')


print('Podpunkt D: Stworzyłem przykładową tabelkę z osobami które poprawiają kolukwium:')

poprawa = {
    'Numer_albumu': [71397, 71398],
    'Ocena_z_poprawy': [5, 4],
}

df_dane_z_poprawy = pd.DataFrame(poprawa)
print(df_dane_z_poprawy)
polaczona_tabela2 = pd.merge(df_dane, df_dane_z_poprawy, on='Numer_albumu', how='left')
print(f'Połączona tabela: \n {polaczona_tabela2.to_string()}')


print('Podpunkt E: Zapisanie pliku do csv')
polaczona_tabela2.to_csv('Polaczona_tabela2.csv', index=False)


print('Podpunkt G, dodaje nowego studenta:')

nowy_student = pd.DataFrame ({
    'Numer_albumu': [76543],
    'Imie': ['Mateusz'],
    'Nazwisko': ['Spóżnialski'],
    'Ocena_z_kolokwium': [3],
    'Wiek': [29],
})
df_dane2 = pd.concat([df_dane, nowy_student], ignore_index=True)
print(df_dane2)


print('Podpunkt H, szukam unikalne oceny:')

unikalne_oceny = df_dane2['Ocena_z_kolokwium'].nunique('Ocena_z_kolokwium')
print(unikalne_oceny)


print('Podpunkt I, szukam oceny równej 5:')

wzor = df_dane2[df_dane2['Ocena_z_kolokwium'] == 5]
print(wzor)