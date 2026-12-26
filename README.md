# 🚗 Vehicle Sales Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Render](https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white)

## 📌 Sobre o projeto

Vehicle Sales Analytics é uma aplicação web interativa desenvolvida para análise exploratória de anúncios de veículos do mercado automotivo norte-americano.

O projeto integra técnicas de tratamento e análise de dados, visualização interativa e desenvolvimento de aplicações web com Python.

Desenvolvido como parte da formação em Analista de Dados da TripleTen.

## 🎯 Objetivos

- Realizar a análise exploratória dos dados.
- Identificar e tratar inconsistências.
- Garantir a qualidade e a integridade dos registros.
- Desenvolver indicadores de negócio.
- Construir um dashboard interativo.
- Disponibilizar a aplicação em um ambiente de nuvem.

## 🛠️ Tecnologias utilizadas

| Tecnologia       | Finalidade                         |
| ---------------- | ---------------------------------- |
| Python           | Linguagem de programação           |
| Pandas           | Manipulação e tratamento dos dados |
| Plotly Express   | Visualizações interativas          |
| Streamlit        | Desenvolvimento da aplicação web   |
| Jupyter Notebook | Análise exploratória               |
| Git e GitHub     | Controle de versão                 |
| Render           | Implantação em nuvem               |

## 📊 Conjunto de dados

O conjunto de dados original possui 51.525 registros e 13 variáveis relacionadas aos anúncios de veículos.

As informações incluem:

- Preço anunciado.
- Modelo e ano-modelo.
- Estado de conservação.
- Quantidade de cilindros.
- Tipo de combustível.
- Valores de odômetro.
- Transmissão e categoria.
- Cor e tração.
- Data de publicação.
- Tempo de permanência do anúncio.

## 🔄 Arquitetura do projeto

```mermaid
flowchart TD
    A[Dataset original CSV] --> B[Inspeção dos dados]
    B --> C[Limpeza e transformação]
    C --> D[Validação da qualidade]
    D --> E[Análise exploratória]
    D --> F[Dataset tratado CSV]
    F --> G[Streamlit]
    G --> H[Dashboard interativo]
    H --> I[Deploy no Render]
```

## 📂 Estrutura do projeto

```text
vehicle-sales-analytics/
├── .streamlit/
│   └── config.toml
├── data/
│   └── vehicles_clean.csv
├── notebooks/
│   └── EDA.ipynb
├── vehicles_us.csv
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🧹 Tratamento dos dados

O processo de tratamento contemplou:

- Inspeção da estrutura do conjunto de dados.
- Identificação de valores ausentes.
- Verificação de registros duplicados.
- Investigação de inconsistências.
- Imputação de dados por agrupamentos.
- Padronização dos tipos de dados.
- Criação de indicadores de qualidade.
- Testes de integridade com assert.

Os 51.525 registros originais foram preservados.

Os valores ausentes das variáveis price e odometer foram mantidos intencionalmente para evitar distorções nas principais visualizações.

## 📈 Principais resultados

| Indicador                         |     Resultado |
| --------------------------------- | ------------: |
| Total de anúncios                 |        51.525 |
| Preço médio                       | US$ 12.323,31 |
| Preço mediano                     |  US$ 9.495,00 |
| Odômetro médio                    |       116.045 |
| Tempo médio anunciado             |     39,6 dias |
| Correlação entre preço e odômetro |       -0,4594 |

### Insights

- A faixa de preço predominante está entre US$ 5.000 e US$ 10.000.
- Existe uma correlação negativa moderada entre preço e odômetro.
- SUV, Truck e Sedan representam aproximadamente 71,64% dos anúncios.
- Veículos em melhores estados de conservação tendem a apresentar preços medianos superiores.

## 💻 Funcionalidades do dashboard

### Indicadores de desempenho

- Total de anúncios.
- Preço médio.
- Preço mediano.
- Odômetro médio.
- Tempo médio anunciado.

### Filtros interativos

- Categoria do veículo.
- Estado de conservação.
- Tipo de combustível.
- Transmissão.
- Ano-modelo.
- Faixa de preço.

### Visualizações

- Histograma de odômetro.
- Gráfico de dispersão entre preço e odômetro.
- Histograma de preços.
- Quantidade de anúncios por categoria.
- Boxplot de preços por condição.

### Recursos adicionais

- Tema escuro.
- Controle da escala visual pelo percentil 99.
- Tabela interativa.
- Exportação dos dados filtrados em CSV.
- Cache no carregamento dos dados.
- Tratamento de resultados vazios.

## 🚀 Como executar localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/Jv-ghost/vehicle-sales-analytics.git
cd vehicle-sales-analytics
```

### 2. Criar o ambiente virtual

```bash
python -m venv vehicles_env
```

### 3. Ativar o ambiente virtual

Windows PowerShell:

```powershell
.\vehicles_env\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source vehicles_env/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Executar a aplicação

```bash
streamlit run app.py
```

Acesse:

http://localhost:10000

## ☁️ Deploy

A aplicação está hospedada na plataforma Render e disponível publicamente.

🌐 [Acessar aplicação](https://vehicle-sales-analytics.onrender.com)

A aplicação utiliza uma instância gratuita, podendo apresentar uma demora inicial no carregamento após períodos de inatividade.

## ⚠️ Limitações

Os dados representam anúncios de veículos, não transações de vendas efetivamente realizadas.

Alguns valores de ano-modelo e quantidade de cilindros foram imputados estatisticamente.

As relações identificadas na análise não implicam necessariamente causalidade.

## 👨‍💻 Autor

João Vitor

GitHub: https://github.com/Jv-ghost
