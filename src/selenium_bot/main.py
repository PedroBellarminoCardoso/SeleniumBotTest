from selenium import webdriver
from selenium.webdriver.common.by import By #importar o WebDriver para abrir o navegador.
from selenium.webdriver.common.keys import Keys #Para usar os teclas como ENTER.
from selenium.webdriver.support.ui import WebDriverWait #Para poder usr o Scroll.
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time #Para poder usar o sleep time


def main(): #Função Principal para abrir o Chrome.
    driver = webdriver.Chrome()
    driver.maximize_window() #Deixar o navegador em tela cheia.

    driver.get("https://automationexercise.com/") #Link do site

    wait = WebDriverWait(driver, 10)

    # ==========================================
    # 1. Clicar em Products
    # ==========================================

    produtos = wait.until(
        EC.element_to_be_clickable( #Espera até o elemento se tornar clicavél
            (By.XPATH, "//a[contains(text(), 'Products')]") #Clicando no "Products" com o XPATH
        )
    )

    produtos.click() #Clica na Aba produto

    # ==========================================
    # 2. Campo Search Product
    # ==========================================

    campo_pesquisa = wait.until(
        EC.element_to_be_clickable( #Espera até o elemento se tornar clicavél
            (By.NAME, "search") #Pega o elemento pelo NOME (By name)
        )
    )

    campo_pesquisa.click()
    campo_pesquisa.send_keys("Shirt") #Escrive a palavra "Shirt" na barra de pesquisa.

    # ==========================================
    # 4. Clicar no botão Search
    # ==========================================

    botao_pesquisa = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "submit_search") #Clica e espera o botão de pesquisar terminar de chamar.
        )
    )

    botao_pesquisa.click() #Clica no botão de lupa do icone da barra de pesquisa.

    # ==========================================
    # 5. Esperar resultados
    # ==========================================

    time.sleep(1) #Espera um segundo.

    # ==========================================
    # 6. Scroll
    # ==========================================

    driver.execute_script(
        "window.scrollBy(0, 500);" #Dá o Scroll .
    )

    input("Pressione ENTER para fechar...") #Ao Pressionar ENTER fecha o programa.

    driver.quit()


if __name__ == "__main__":
    main()