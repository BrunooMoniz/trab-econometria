## PONTIFÍCIA UNIVERSIDADE CATÓLICA DE MINAS GERAIS

### CURSO DE CIÊNCIAS ECONÔMICAS

**Disciplina:** Econometria de Séries Temporais

**Trabalho:** Análise da Estacionariedade de Séries Temporais – Orientações Gerais

**Aluno:** [Nome do Aluno]

**Data de Entrega:** 11 de Novembro de 2025

---

### 1. Tema

O tema escolhido para este trabalho é a análise da série temporal do preço de fechamento diário do **Ethereum (ETH)**, cotado em **dólares americanos (USD)**. A análise abrange os últimos três meses, de 10 de agosto de 2025 a 11 de novembro de 2025.

### 2. Estrutura do Trabalho

#### 2.1. Introdução

O Ethereum é a segunda maior criptomoeda em capitalização de mercado e uma plataforma fundamental para finanças descentralizadas (DeFi) e contratos inteligentes. A volatilidade de seu preço atrai grande interesse de investidores, especuladores e acadêmicos. A análise de sua série temporal de preços é crucial para entender seu comportamento, identificar padrões e desenvolver modelos preditivos. Este estudo tem como objetivo principal investigar a estacionariedade da série de preços do ETH/USD, uma propriedade estatística fundamental para a modelagem econométrica de séries temporais. A análise de uma série não estacionária pode levar a regressões espúrias e conclusões inválidas. Portanto, a verificação e o tratamento da não estacionariedade são etapas indispensáveis. Os dados foram coletados através da API do Yahoo Finance.

#### 2.2. Objetivos

**Objetivo Geral:**

Analisar a estacionariedade da série temporal do preço de fechamento diário do Ethereum (ETH/USD) nos últimos três meses.

**Objetivos Específicos:**

1.  Visualizar e descrever as principais características da série temporal.
2.  Analisar as funções de autocorrelação (FAC) e autocorrelação parcial (FACP) para identificar a presença de dependência temporal.
3.  Aplicar os testes de raiz unitária de Dickey-Fuller Aumentado (ADF) e KPSS para verificar formalmente a estacionariedade da série.
4.  Caso a série não seja estacionária, aplicar as transformações necessárias e reavaliar a estacionariedade.
5.  Discutir e interpretar os resultados obtidos.

#### 2.3. Metodologia

A metodologia deste trabalho consiste em uma análise econométrica de série temporal. Primeiramente, os dados diários de preço do ETH/USD foram coletados e organizados. Em seguida, foi realizada uma análise gráfica para identificar visualmente a presença de tendência, ciclos ou sazonalidade. A análise prosseguiu com o cálculo e a plotagem das funções de autocorrelação (FAC) e autocorrelação parcial (FACP) para avaliar a estrutura de dependência temporal da série. Para uma verificação formal da estacionariedade, foram aplicados dois testes de raiz unitária: o teste de Dickey-Fuller Aumentado (ADF), cuja hipótese nula é a de que a série possui raiz unitária (não é estacionária), e o teste de Kwiatkowski-Phillips-Schmidt-Shin (KPSS), cuja hipótese nula é a de que a série é estacionária em torno de uma tendência determinística. Com base nos resultados, a série foi diferenciada para remover a tendência e os testes foram reaplicados para confirmar a estacionariedade da série transformada. Todo o processo foi realizado utilizando a linguagem de programação Python com as bibliotecas `pandas`, `matplotlib` e `statsmodels`.

### 3. Etapas Analíticas Obrigatórias

#### 3.1. Visualização da Série

A primeira etapa da análise consiste na visualização da série temporal do preço de fechamento do ETH/USD. O gráfico abaixo exibe a evolução do preço e do volume de negociação ao longo do período analisado.

![Série Temporal do Preço e Volume do Ethereum](grafico_serie_temporal.png)

**Figura 1:** Série Temporal do Preço de Fechamento e Volume de Negociação do ETH/USD (10/08/2025 a 11/11/2025).

Observando o gráfico do preço de fechamento, é possível notar uma clara **tendência de queda** ao longo do período, embora com alta volatilidade. A série não parece oscilar em torno de uma média constante, o que é um forte indicativo visual de **não estacionariedade**. O volume de negociação também apresenta flutuações significativas, mas não demonstra uma tendência tão clara quanto a série de preços.

#### 3.2. Análise do Correlograma

Para investigar a estrutura de dependência temporal, foram plotadas a Função de Autocorrelação (FAC) e a Função de Autocorrelação Parcial (FACP).

![Correlograma da Série Original](grafico_correlograma.png)

**Figura 2:** Função de Autocorrelação (FAC) e Função de Autocorrelação Parcial (FACP) da série original de preços do ETH/USD.

A FAC mostra um **decaimento muito lento** e as autocorrelações são positivas e estatisticamente significativas para um grande número de defasagens. Este é um comportamento clássico de uma série não estacionária com forte tendência. A FACP, por sua vez, apresenta um pico significativo na primeira defasagem, que é típico de um processo autorregressivo de ordem 1 (AR(1)), mas a persistência na FAC é o sinal dominante de não estacionariedade.

#### 3.3. Testes de Estacionariedade

Para confirmar formalmente as suspeitas levantadas pela análise visual e pelo correlograma, foram realizados os testes de Dickey-Fuller Aumentado (ADF) e KPSS.

**Testes na Série Original:**

*   **Teste ADF:**
    *   Estatística do teste: -1.6896
    *   Valor-p: 0.4365
    *   **Conclusão:** Como o valor-p (0.4365) é maior que o nível de significância de 5% (0.05), **não se rejeita a hipótese nula**. O teste indica que a série **não é estacionária**.

*   **Teste KPSS:**
    *   Estatística do teste: 1.1873
    *   Valor-p: 0.0100
    *   **Conclusão:** Como o valor-p (0.0100) é menor que o nível de significância de 5% (0.05), **rejeita-se a hipótese nula**. O teste indica que a série **não é estacionária**.

Ambos os testes corroboram a conclusão de que a série de preços do ETH/USD é não estacionária. Para torná-la estacionária, foi aplicada a **primeira diferença**.

**Análise da Série Diferenciada:**

A série foi transformada calculando-se a diferença entre cada observação e a observação anterior (Yt - Yt-1). O gráfico abaixo mostra a série original e a série após a primeira diferenciação.

![Série Original e Diferenciada](grafico_serie_diferenciada.png)

**Figura 3:** Comparação entre a série original e a série em primeira diferença.

A série diferenciada parece flutuar em torno de uma média zero, sem uma tendência clara, o que sugere que a transformação foi eficaz em remover a não estacionariedade. O correlograma da série diferenciada também foi analisado.

![Correlograma da Série Diferenciada](grafico_correlograma_diferenciada.png)

**Figura 4:** FAC e FACP da série em primeira diferença.

O correlograma da série diferenciada não exibe mais o padrão de decaimento lento. As autocorrelações caem para dentro do intervalo de confiança rapidamente, indicando que a série se tornou estacionária.

**Testes na Série Diferenciada:**

*   **Teste ADF:**
    *   Estatística do teste: -7.1814
    *   Valor-p: 0.0000
    *   **Conclusão:** Com um valor-p próximo de zero, **rejeita-se a hipótese nula**. O teste indica que a série diferenciada **é estacionária**.

*   **Teste KPSS:**
    *   Estatística do teste: 0.1059
    *   Valor-p: 0.1000
    *   **Conclusão:** Com um valor-p de 0.10, **não se rejeita a hipótese nula**. O teste indica que a série diferenciada **é estacionária**.

Após a aplicação da primeira diferença, ambos os testes confirmam que a série se tornou estacionária.

#### 3.4. Discussão dos Resultados

A análise conjunta da visualização gráfica, dos correlogramas e dos testes de raiz unitária permitiu identificar de forma robusta a natureza não estacionária da série de preços do Ethereum. A presença de uma tendência clara e o decaimento lento da função de autocorrelação foram os primeiros indicativos. Os testes de ADF e KPSS confirmaram formalmente essa característica, com ambos apontando para a não estacionariedade da série em nível. A aplicação da primeira diferença se mostrou uma transformação adequada, resultando em uma nova série (as variações diárias do preço) que, segundo os mesmos testes, é estacionária. Isso significa que a série de preços do ETH/USD é **integrada de ordem um, I(1)**. Essa conclusão é fundamental, pois indica que modelos econométricos como ARIMA devem ser aplicados sobre a série diferenciada, e não sobre a série original, para evitar resultados espúrios.

### 4. Conclusão

Este trabalho se propôs a analisar a estacionariedade da série de preços do ETH/USD. Através de uma metodologia que combinou análise gráfica e testes estatísticos formais, foi concluído que a série de preços em nível é não estacionária, mas sua primeira diferença é estacionária, caracterizando-a como uma série integrada de ordem um (I(1)). O estudo cumpriu seus objetivos, demonstrando a importância da verificação da estacionariedade em análises de séries temporais financeiras. Como sugestão para continuidade, estudos futuros poderiam se concentrar na estimação de um modelo ARIMA para a série, utilizando os resultados aqui obtidos para a ordem de integração, e avaliar sua capacidade de previsão.

### 5. Referências Bibliográficas

-   Dickey, D. A., & Fuller, W. A. (1979). Distribution of the Estimators for Autoregressive Time Series with a Unit Root. *Journal of the American Statistical Association*, 74(366), 427-431.
-   Kwiatkowski, D., Phillips, P. C. B., Schmidt, P., & Shin, Y. (1992). Testing the null hypothesis of stationarity against the alternative of a unit root. *Journal of Econometrics*, 54(1-3), 159-178.
-   Yahoo Finance. (2025). *Ethereum (ETH-USD) Historical Data*. Recuperado de [https://finance.yahoo.com](https://finance.yahoo.com)
