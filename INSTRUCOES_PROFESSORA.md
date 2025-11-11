# Instruções para Reprodução dos Resultados

**Prezada Professora,**

Este documento contém as instruções completas para reproduzir todos os resultados do trabalho de Econometria sobre Séries Temporais.

## Arquivos Entregues

1. **Trabalho_Econometria_ETH_Final.docx** - Documento Word formatado em Arial 12 com todas as respostas
2. **trab-econometria.zip** - Arquivo ZIP contendo todo o código, dados e gráficos
3. **Repositório Git Local** - Todos os arquivos estão versionados com Git

## Como Reproduzir os Resultados

### Passo 1: Extrair os arquivos

Extraia o arquivo `trab-econometria.zip` em um diretório de sua preferência.

### Passo 2: Instalar as dependências

Abra um terminal no diretório extraído e execute:

```bash
pip install -r requirements.txt
```

As bibliotecas necessárias são:
- pandas (manipulação de dados)
- numpy (cálculos numéricos)
- matplotlib (visualizações)
- statsmodels (testes econométricos)
- scipy (funções estatísticas)

### Passo 3: Coletar os dados (opcional)

Se desejar coletar os dados novamente:

```bash
python coletar_dados.py
```

**Nota:** Os dados já estão incluídos no arquivo `dados_eth_usd.csv`, então este passo é opcional.

### Passo 4: Executar a análise

Execute o script principal:

```bash
python analise_econometrica.py
```

Este script irá:
1. Carregar os dados do arquivo CSV
2. Gerar o gráfico da série temporal
3. Calcular e plotar FAC e FACP
4. Aplicar os testes de Dickey-Fuller e KPSS
5. Aplicar a primeira diferença
6. Repetir os testes na série diferenciada
7. Salvar todos os gráficos em formato PNG

### Passo 5: Verificar os resultados

Os seguintes arquivos serão gerados:

**Gráficos:**
- `grafico_serie_temporal.png` - Visualização da série temporal e volume
- `grafico_correlograma.png` - FAC e FACP da série original
- `grafico_serie_diferenciada.png` - Comparação série original vs diferenciada
- `grafico_correlograma_diferenciada.png` - FAC e FACP da série diferenciada

**Saída no terminal:**
- Estatísticas descritivas
- Resultados dos testes ADF e KPSS
- Conclusões sobre estacionariedade

## Estrutura dos Arquivos

```
trab-econometria/
│
├── README.md                                    # Documentação completa
├── INSTRUCOES_PROFESSORA.md                     # Este arquivo
├── dados_eth_usd.csv                            # Dados coletados (93 observações)
├── coletar_dados.py                             # Script de coleta de dados
├── analise_econometrica.py                      # Script principal de análise
├── trabalho_econometria.md                      # Trabalho em Markdown
├── Trabalho_Econometria_ETH_Final.docx          # Trabalho em Word (Arial 12)
├── requirements.txt                             # Dependências Python
└── [gráficos].png                               # Gráficos gerados
```

## Resultados Esperados

### Série Original (ETH/USD)
- **Teste ADF**: p-valor = 0.4365 → Não estacionária
- **Teste KPSS**: p-valor = 0.0100 → Não estacionária

### Série Diferenciada (1ª diferença)
- **Teste ADF**: p-valor ≈ 0.0000 → Estacionária
- **Teste KPSS**: p-valor = 0.1000 → Estacionária

**Conclusão**: A série é integrada de ordem 1, I(1).

## Observações Importantes

1. Os dados foram coletados em 11/11/2025, então se executar o script de coleta em outra data, os dados serão diferentes.
2. Para garantir a reprodutibilidade exata, utilize o arquivo `dados_eth_usd.csv` fornecido.
3. Todos os gráficos estão incluídos no documento Word final.
4. O repositório Git local está configurado com um commit inicial contendo todos os arquivos.

## Contato

Em caso de dúvidas sobre a reprodução dos resultados, favor entrar em contato.

---

**Atenciosamente,**

Aluno de Ciências Econômicas - PUC Minas
