from selenium import webdriver
from selenium.webdriver.common.by import By
from amazon import pesquisa
import re

driver = webdriver.Chrome() #definir navegador

driver.get("https://www.mercadolivre.com.br/")


pesquisa_ml = driver.find_element(By.ID, "cb1-edit")
pesquisa(pesquisa_ml, "Notebook")

textos = driver.find_elements(By.CLASS_NAME, "poly-box.poly-component__title") #encadeamento de classes / elemento de texto da pagina
count = 1 #contador para estabelecer um limite para a quantidade de produtos

mercado_livre = { #lista de dicionario para separar cada item
    "Marca" : [], 
    "Nome do produto" : [],
    "Vendedor": [],
    "Preço" : [],
    "Avaliação" : []
}

textos = driver.find_elements(By.CLASS_NAME, "poly-box.poly-component__title") #encadeamento de classes / elemento de texto da pagina
marcas= driver.find_elements(By.CLASS_NAME, "poly-component__brand")
vendedores = driver.find_elements(By.CLASS_NAME, "poly-component__seller")
precos = driver.find_elements(By.CLASS_NAME, "andes-money-amount.andes-money-amount--cents-superscript")
avaliacoes = driver.find_elements(By.CLASS_NAME, 'poly-reviews__rating')
count = 1 #contador para estabelecer um limite para a quantidade de produtos

mercado_livre = { #lista de dicionario para separar cada item
    "Marca" : [], 
    "Nome do produto" : [],
    "Vendedor": [],
    "Preço" : [],
    "Avaliação" : []
}

for marca, vendedor, preco, avaliacao in zip(marcas, vendedores, precos, avaliacoes):
    if count == 21: #Se o contador citado acima atingir o limite minimo de produtos
        break
    
    mercado_livre["Marca"].append(marca.text) #pega o texto desse elemento e joga na lista dentro do dicionario
    mercado_livre["Nome do produto"].append("Notebook") #Como a pesquisa é sobre notebook, não há a necessidade de pegar um elemento para ele
    vendedor = re.sub(r"Por\s", "", vendedor.text)
    mercado_livre["Vendedor"].append(vendedor) #pega o texto desse elemento e joga na lista dentro do dicionario

    if 'R$' in preco.text:
        preco = preco.text.replace("R$\n", "")

    mercado_livre["Preço"].append(f"{re.sub(r"\.", "", preco)}.00") #pega o texto desse elemento e joga na lista dentro do dicionario
    mercado_livre["Avaliação"].append(avaliacao.text) #tenta pegar esse elemento e joga na lista, se não for possivel...       
    count += 1 #itera o contador por 1 até ele atingir a condição acima

driver.close()

