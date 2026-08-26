# SeleniumBotTest

Primeiro projeto de estudo utilizando Python e Selenium WebDriver para automação web.

O projeto automatiza um fluxo simples de navegação e pesquisa dentro do site Automation Exercise, uma plataforma criada para testes de automação.

## Site utilizado

https://automationexercise.com/

### Página inicial do site

<img width="1366" height="618" alt="Página inicial do Automation Exercise" src="https://github.com/user-attachments/assets/bd6f7e96-4885-4b67-8378-897c875af82d" />

---

## Fluxo da automação

O bot inicia acessando a página inicial do site.

Em seguida, o Selenium localiza e clica na opção **Products** para acessar a página de produtos.

<img width="1349" height="613" alt="Página Products" src="https://github.com/user-attachments/assets/d16a9ddd-3da2-4ed6-8b5e-4c846a761810" />

---

### Fechamento do anúncio

Ao acessar a página de produtos, pode ser exibido um anúncio sobreposto à página.

Atualmente, é necessário clicar manualmente em **Close** para que a automação continue a execução.

<img width="1348" height="623" alt="Anúncio exibido na página" src="https://github.com/user-attachments/assets/b89f63a1-e34d-4d36-b8e9-efa7cc62e6a5" />

> Observação: o fechamento automático desse anúncio ainda não foi implementado.

---

### Pesquisa de produto

Após o fechamento do anúncio, o Selenium localiza a barra **Search Product**.

O bot então:

1. Clica no campo de pesquisa;
2. Digita o termo **Shirt** utilizando `send_keys()`;
3. Executa a pesquisa.

<img width="1365" height="616" alt="Pesquisa pelo produto Shirt" src="https://github.com/user-attachments/assets/81dafb2a-4d04-4aea-9581-42140b3a4da0" />

---

### Exibição dos resultados

Após realizar a pesquisa, o programa aguarda alguns segundos para que os resultados sejam carregados.

Em seguida, o Selenium executa um scroll para baixo, permitindo visualizar as primeiras opções encontradas.

<img width="1365" height="611" alt="Resultados da pesquisa" src="https://github.com/user-attachments/assets/9e3d4b70-4c7f-4799-af9c-04cf2e256315" />
