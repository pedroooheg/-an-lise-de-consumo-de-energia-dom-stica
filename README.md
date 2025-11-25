
# 🔌 Análise de Consumo de Energia Residencial  
### Série Temporal + Modelagem ARIMA + Estruturas Probabilísticas no Redis  
**Dataset:** UCI Household Electric Power Consumption

---

## 📁 Estrutura do Repositório

```
/notebooks/
    01_exploracao_serie_temporal.ipynb
    02_modelagem_arima.ipynb
    03_redis_bloom_cms.ipynb

/data/
    /raw/        (opcional – arquivo bruto é baixado pelo script)
    /processed/
        household_power_2008_2010.parquet

/src/
    download_data.py
    preprocess_data.py

README.md
ENUNCIADO.md
```

---

# 📘 Descrição do Dataset

O dataset **Individual Household Electric Power Consumption** foi coletado por medidores instalados em uma residência na França e disponibilizado pela **Electricité de France (EDF)**.  
Posteriormente, a Universidade da Califórnia, Irvine (**UCI**) organizou e publicou os dados no repositório **UCI Machine Learning Repository**, amplamente reconhecido pela comunidade científica.

### 🔍 Como os dados foram coletados?

- Medição contínua por **sensores elétricos instalados na residência**  
- Coleta em **intervalos de 1 minuto**  
- Utilização de sub-medidores (sub-metering) para medir circuitos específicos

### 📁 Tipos de variáveis coletadas

- **Global_active_power (kW)** — potência ativa total  
- **Global_reactive_power (kVAR)**  
- **Voltage (volts)**  
- **Global_intensity (ampères)**  
- **Sub_metering_1, 2, 3** — potência em circuitos específicos  

### 🕒 Período coberto

- **16/12/2006 até 26/11/2010**
- Total aproximado: **2.075.259 amostras**

### 🔗 Fonte Oficial

- Página da UCI:  
  https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption

---

# ✂️ Redução do Dataset

O dataset completo contém mais de **2 milhões de linhas**, o que é pesado para análise, modelagem ARIMA e processamento em Redis.

Por isso, reduzimos para o período:

> **2008–2010**

### ✔ Justificativas

- Contém **ciclos sazonais completos** (anos inteiros)  
- Volume reduzido (~200 mil linhas), acelerando:
  - carregamento  
  - reamostragem para séries horárias  
  - testes de ARIMA  
  - execução de estruturas probabilísticas em Redis  
- Mantém representatividade: há padrões diários e sazonais bem definidos  
- Permite trabalhar confortavelmente em notebooks sem perda de qualidade analítica  

---

# 🧪 Notebooks do Projeto

## 📓 **01 — Exploração da Série Temporal**
Inclui:

- Visualização da série temporal bruta e horária  
- Identificação de padrões diários, semanais e sazonais  
- Cálculo de **médias móveis** (24h, 7 dias, 30 dias)  
- Discussão sobre tendência, ruído e sazonalidade  
- Plot de exemplo por semana

## 📓 **02 — ACF, PACF e Modelagem ARIMA**
Inclui:

- Teste de estacionariedade (ADF)  
- Primeira diferenciação (d=1)  
- Análise dos gráficos:
  - **ACF → sugestão de q=2**  
  - **PACF → sugestão de p=2**  
- Treinamento ARIMA(2,1,2)  
- Previsão para 20% finais da série  
- Avaliação quantitativa:
  - **MSE ≈ 0.526**
  - **RMSE ≈ 0.725**  
- Discussão sobre erros e limitações do modelo

## 📓 **03 — Redis: Bloom Filter + Count-Min Sketch**

Estruturas probabilísticas utilizadas:

### 🌸 Bloom Filter — detecção de dias “críticos”
- Dias em que o consumo máximo diário > 5.0 kW  
- 609 dias marcados como críticos  
- Consultas instantâneas:  
  “Este dia já teve pico crítico?”

### 📦 Count-Min Sketch — faixas de consumo
- Discretização do consumo horário em 6 faixas  
- Contagem aproximada de frequência  
- Comparação com valores exatos  
- Como o CMS estava superdimensionado, NÃO houve colisões  
  - resultado aproximado = exato (erro 0)

Conclusão:  
Redis é extremamente eficiente para consultas rápidas, com consumo mínimo de memória.

---

# 🚀 Como Executar o Projeto

## 1️⃣ Criar ambiente virtual

```bash
python -m venv .venv
.venv\Scriptsctivate   # Windows
```

## 2️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

## 3️⃣ Rodar o Jupyter Notebook

```bash
jupyter notebook
```

---

## 🐳 Pré-requisito: Instalar o Docker Desktop

Para executar o Redis e o módulo RedisBloom, é necessário ter o **Docker Desktop** instalado no sistema.

### 🔧 Instalação

- **Windows / MacOS:**  
  Download oficial: https://www.docker.com/products/docker-desktop/

- Após instalar, abra o Docker Desktop e confirme que o daemon está rodando.

Você pode testar no terminal:

```bash
docker --version
docker ps



# 🐳 Executando o Redis + RedisBloom (Docker)

```bash
docker run -d --name redis-bloom -p 6379:6379 redislabs/rebloom
```

Testar conexão:

```python
import redis
r = redis.Redis(host="localhost", port=6379)
r.ping()   # deve retornar True
```

---

# 📝 Scripts Auxiliares

### 📥 **src/download_data.py**
Baixa automaticamente o dataset bruto da UCI.

### 🔧 **src/preprocess_data.py**
- Converte para `datetime`  
- Seleciona período 2008–2010  
- Converte colunas numéricas  
- Salva em formato parquet otimizado  

---

# 🧾 Licença
Este projeto é para fins acadêmicos, disciplina de **Ciência de Dados**.

---

# 🤝 Autores
- **Ednaldo Junior**  
- **André Luis**  
- **Pedro Gomes**
