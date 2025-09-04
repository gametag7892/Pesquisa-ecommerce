from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
import re

driver = webdriver.Chrome() #definir navegador

driver.get('https://www.amazon.com.br/') #vai para o site dentro do parenteses
driver.refresh()

original_window = driver.current_window_handle #define a janela atual como a janela de origem (na linha 35 vai fazer mais sentido do porque eu defini uma janela de origem)
wait = WebDriverWait(driver, 10) #ele vai fazer com que o driver espere antes de fazer qualquer ação (Ele é utilizado apenas na linha 33 desse codigo)

pesquisa_amazon = driver.find_element(By.ID, "twotabsearchtextbox") #elemento da pagina referente a pesquisa de itens
produto = 'Notebook'

def pesquisa(a, b):
    a.send_keys(b) #escreve na barra de pesquisa
    a.send_keys(Keys.ENTER) #pressiona enter

pesquisa(pesquisa_amazon, produto)

textos = driver.find_elements(By.CLASS_NAME, "a-size-base-plus.a-color-base.a-text-normal") #encadeamento de classes / elemento de texto da pagina
count = 1 #contador para estabelecer um limite para a quantidade de produtos

amazon = { #lista de dicionario para separar cada item
    "Marca" : [], 
    "Nome do produto" : [],
    "Vendedor": [],
    "Preço" : [],
    "Avaliação" : []
}

for texto in textos:
    ActionChains(driver)\
    .key_down(Keys.CONTROL)\
    .click(texto)\
    .key_up(Keys.CONTROL)\
    .perform() #ação de apertar CONTROL(CTRL) + CLICK ESQUERDO

    wait.until(EC.number_of_windows_to_be(2)) #Aguarda um tempo até a segunda janela aparecer
    for window_handle in driver.window_handles: #loop que percorre valor de cada janela
        if window_handle != original_window: #verifica se a janela não é igual a janela de origem
            driver.switch_to.window(window_handle) #se a condição for verdadeira ele vai mudar pra outra janela
            break #encerra o loop

    amazon["Marca"].append(driver.find_element(By.CLASS_NAME, "a-size-base.po-break-word").text) #pega o texto desse elemento e joga na lista dentro do dicionario
    amazon["Nome do produto"].append("Notebook") #Como a pesquisa é sobre notebook, não há a necessidade de pegar um elemento para ele
    
    try:
        amazon["Vendedor"].append(re.sub(r"[.]\w+", "", driver.find_element(By.CLASS_NAME, "offer-display-feature-text .a-spacing-none ").text)) #pega o texto desse elemento e joga na lista dentro do dicionario
    except:
        amazon["Vendedor"].append("Sem vendedor") #pega o texto desse elemento e joga na lista dentro do dicionario
    
    amazon["Preço"].append(f"{re.sub(r"\.", "", driver.find_element(By.CLASS_NAME, "a-price-whole").text)}.{driver.find_element(By.CLASS_NAME, "a-price-fraction").text}") #pega o texto desse elemento e joga na lista dentro do dicionario

    try:
        amazon["Avaliação"].append(re.sub(r',', '.', driver.find_element(By.CLASS_NAME, 'a-size-base .a-color-base').text)) #tenta pegar esse elemento e joga na lista, se não for possivel...
    except:
        amazon["Avaliação"].append("Sem avaliação") #... ele vai jogar pra dentro da lista que esse elemento não possui avaliação

    if count == 20: #Se o contador citado acima atingir o limite minimo de produtos
        driver.close() #fecha a janela atual
        driver.switch_to.window(original_window)
        break #ele encerra o loop
    else:
        driver.close() # fecha a janela
        driver.switch_to.window(original_window) #faz com que o programa volte para a janela original 
        #(É uma boa pratica sempre fazer isso porque nunca se sabe se o "ponteiro" do selenium vai estar na janela fechada)
        count += 1 #itera o contador por 1 até ele atingir a condição acima

driver.close()