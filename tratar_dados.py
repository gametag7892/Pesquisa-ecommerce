from amazon import *
from mercadolivre import *
from openpyxl import Workbook

wb = Workbook()

ws = wb.active
ws.title = "Amazon"

wb.create_sheet("Mercado Livre")
w_ml = wb["Mercado Livre"]

nomes_colunas = list(amazon.keys())

for num_coluna, nome_coluna in enumerate(nomes_colunas, start=1):
    celula = ws.cell(row=1, column=num_coluna)
    celula.value = nome_coluna
    lista_valores = amazon[nome_coluna]
    for num_linha, valor in enumerate(lista_valores, start=2):
        celula = ws.cell(row=num_linha, column=num_coluna)
        celula.value = valor

for num_coluna, nome_coluna in enumerate(nomes_colunas, start=1):
    celula = w_ml.cell(row=1, column=num_coluna)
    celula.value = nome_coluna
    lista_valores = mercado_livre[nome_coluna]
    for num_linha, valor in enumerate(lista_valores, start=2):
        celula = w_ml.cell(row=num_linha, column=num_coluna)
        celula.value = valor

wb.save("Validar_dados.xlsx")