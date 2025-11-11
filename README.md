# Trabalho de Econometria - Análise de Séries Temporais

## Descrição

Este repositório contém o trabalho completo de análise econométrica de séries temporais do preço do Ethereum (ETH/USD) dos últimos três meses, desenvolvido para a disciplina de Econometria de Séries Temporais da PUC Minas.

## Estrutura do Repositório

```
trab-econometria/
│
├── README.md                                    # Este arquivo
├── dados_eth_usd.csv                            # Dados coletados do ETH/USD
├── coletar_dados.py                             # Script para coleta de dados
├── analise_econometrica.py                      # Script principal de análise
├── trabalho_econometria.md                      # Trabalho em formato Markdown
├── Trabalho_Econometria_ETH_Final.docx          # Trabalho em formato Word (Arial 12)
├── requirements.txt                             # Dependências Python
│
└── Gráficos gerados:
    ├── grafico_serie_temporal.png               # Visualização da série temporal
    ├── grafico_correlograma.png                 # FAC e FACP da série original
    ├── grafico_serie_diferenciada.png           # Série original vs diferenciada
    └── grafico_correlograma_diferenciada.png    # FAC e FACP da série diferenciada
```

## Requisitos

- Python 3.11 ou superior
- Bibliotecas Python (ver `requirements.txt`)

## Instalação

1. Clone este repositório:
```bash
git clone https://github.com/[usuario]/trab-econometria.git
cd trab-econometria
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Como Reproduzir os Resultados

### 1. Coleta de Dados

Execute o script de coleta de dados:

```bash
python3 coletar_dados.py
```

Este script irá:
- Conectar à API do Yahoo Finance
- Coletar dados diários do ETH/USD dos últimos 3 meses
- Salvar os dados em `dados_eth_usd.csv`

### 2. Análise Econométrica

Execute o script de análise:

```bash
python3 analise_econometrica.py
```

Este script irá:
- Carregar os dados coletados
- Gerar visualizações da série temporal
- Calcular e plotar FAC e FACP
- Aplicar testes de estacionariedade (ADF e KPSS)
- Aplicar transformações (primeira diferença)
- Gerar todos os gráficos necessários

## Resultados Principais

### Estatísticas Descritivas
- **Período analisado**: 10/08/2025 a 11/11/2025
- **Número de observações**: 93 dias
- **Preço médio**: $4,197.17
- **Desvio padrão**: $362.07
- **Variação no período**: -18.85%

### Testes de Estacionariedade

**Série Original:**
- Teste ADF: p-valor = 0.4365 → **Não estacionária**
- Teste KPSS: p-valor = 0.0100 → **Não estacionária**

**Série Diferenciada (1ª diferença):**
- Teste ADF: p-valor ≈ 0.0000 → **Estacionária**
- Teste KPSS: p-valor = 0.1000 → **Estacionária**

**Conclusão**: A série de preços do ETH/USD é integrada de ordem 1, I(1).

## Metodologia

1. **Coleta de dados**: API do Yahoo Finance
2. **Visualização**: Gráficos de linha e barras
3. **Análise de autocorrelação**: FAC e FACP
4. **Testes de raiz unitária**: 
   - Dickey-Fuller Aumentado (ADF)
   - Kwiatkowski-Phillips-Schmidt-Shin (KPSS)
5. **Transformação**: Primeira diferença para estacionarização

## Referências

- Dickey, D. A., & Fuller, W. A. (1979). Distribution of the Estimators for Autoregressive Time Series with a Unit Root. *Journal of the American Statistical Association*, 74(366), 427-431.
- Kwiatkowski, D., Phillips, P. C. B., Schmidt, P., & Shin, Y. (1992). Testing the null hypothesis of stationarity against the alternative of a unit root. *Journal of Econometrics*, 54(1-3), 159-178.

## Autor

Trabalho desenvolvido para a disciplina de Econometria de Séries Temporais - PUC Minas

## Licença

Este projeto é de uso acadêmico.
