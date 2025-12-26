import pandas as pd

dane = pd.read_csv('Polaczona_tabela2.csv')

print(f'Wczytanie pliku: \n {dane.to_string()}')