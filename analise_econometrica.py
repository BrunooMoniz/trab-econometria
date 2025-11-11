#!/usr/bin/env python3
"""
Análise Econométrica de Séries Temporais - ETH/USD
Trabalho de Econometria - PUC Minas
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from statsmodels.tsa.stattools import adfuller, kpss
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
import warnings
warnings.filterwarnings('ignore')

# Configurar matplotlib para melhor visualização
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.grid'] = True
plt.rcParams['grid.alpha'] = 0.3

def carregar_dados():
    """Carrega os dados do ETH-USD"""
    df = pd.read_csv('dados_eth_usd.csv')
    df['Data'] = pd.to_datetime(df['Data'])
    df = df.sort_values('Data')
    df.set_index('Data', inplace=True)
    return df

def visualizar_serie(df):
    """3.1. Visualização da Série Temporal"""
    print("\n=== 3.1. VISUALIZAÇÃO DA SÉRIE TEMPORAL ===")
    
    fig, axes = plt.subplots(2, 1, figsize=(14, 10))
    
    # Gráfico 1: Preço de Fechamento
    axes[0].plot(df.index, df['Fechamento'], linewidth=2, color='#1f77b4')
    axes[0].set_title('Série Temporal do Preço do Ethereum (ETH/USD)', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Data', fontsize=12)
    axes[0].set_ylabel('Preço de Fechamento (USD)', fontsize=12)
    axes[0].grid(True, alpha=0.3)
    axes[0].xaxis.set_major_formatter(mdates.DateFormatter('%d/%m/%Y'))
    axes[0].tick_params(axis='x', rotation=45)
    
    # Gráfico 2: Volume de Negociação
    axes[1].bar(df.index, df['Volume'], color='#2ca02c', alpha=0.6)
    axes[1].set_title('Volume de Negociação do Ethereum', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Data', fontsize=12)
    axes[1].set_ylabel('Volume', fontsize=12)
    axes[1].grid(True, alpha=0.3)
    axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%d/%m/%Y'))
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('grafico_serie_temporal.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico da série temporal salvo: grafico_serie_temporal.png")
    plt.close()
    
    # Estatísticas descritivas
    print("\nEstatísticas Descritivas do Preço de Fechamento:")
    print(f"Média: ${df['Fechamento'].mean():.2f}")
    print(f"Desvio Padrão: ${df['Fechamento'].std():.2f}")
    print(f"Mínimo: ${df['Fechamento'].min():.2f}")
    print(f"Máximo: ${df['Fechamento'].max():.2f}")
    print(f"Variação: {((df['Fechamento'].iloc[-1] / df['Fechamento'].iloc[0]) - 1) * 100:.2f}%")
    
    return df['Fechamento']

def analisar_correlograma(serie):
    """3.2. Análise do Correlograma (FAC e FACP)"""
    print("\n=== 3.2. ANÁLISE DO CORRELOGRAMA ===")
    
    fig, axes = plt.subplots(2, 1, figsize=(14, 10))
    
    # FAC - Função de Autocorrelação
    plot_acf(serie, lags=30, ax=axes[0], alpha=0.05)
    axes[0].set_title('Função de Autocorrelação (FAC)', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Defasagem', fontsize=12)
    axes[0].set_ylabel('Autocorrelação', fontsize=12)
    axes[0].grid(True, alpha=0.3)
    
    # FACP - Função de Autocorrelação Parcial
    plot_pacf(serie, lags=30, ax=axes[1], alpha=0.05, method='ywm')
    axes[1].set_title('Função de Autocorrelação Parcial (FACP)', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Defasagem', fontsize=12)
    axes[1].set_ylabel('Autocorrelação Parcial', fontsize=12)
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('grafico_correlograma.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico do correlograma salvo: grafico_correlograma.png")
    plt.close()

def teste_dickey_fuller(serie, nome="Série Original"):
    """Teste de Dickey-Fuller Aumentado (ADF)"""
    print(f"\n--- Teste Dickey-Fuller Aumentado (ADF) - {nome} ---")
    
    resultado = adfuller(serie, autolag='AIC')
    
    print(f"Estatística do teste: {resultado[0]:.6f}")
    print(f"Valor p: {resultado[1]:.6f}")
    print(f"Número de defasagens: {resultado[2]}")
    print(f"Número de observações: {resultado[3]}")
    print("\nValores críticos:")
    for key, value in resultado[4].items():
        print(f"  {key}: {value:.6f}")
    
    if resultado[1] < 0.05:
        print("\n✓ CONCLUSÃO: Rejeita-se H0 - A série É ESTACIONÁRIA (p < 0.05)")
        return True
    else:
        print("\n✗ CONCLUSÃO: Não se rejeita H0 - A série NÃO É ESTACIONÁRIA (p >= 0.05)")
        return False

def teste_kpss(serie, nome="Série Original"):
    """Teste KPSS"""
    print(f"\n--- Teste KPSS - {nome} ---")
    
    resultado = kpss(serie, regression='c', nlags='auto')
    
    print(f"Estatística do teste: {resultado[0]:.6f}")
    print(f"Valor p: {resultado[1]:.6f}")
    print(f"Número de defasagens: {resultado[2]}")
    print("\nValores críticos:")
    for key, value in resultado[3].items():
        print(f"  {key}: {value:.6f}")
    
    if resultado[1] > 0.05:
        print("\n✓ CONCLUSÃO: Não se rejeita H0 - A série É ESTACIONÁRIA (p > 0.05)")
        return True
    else:
        print("\n✗ CONCLUSÃO: Rejeita-se H0 - A série NÃO É ESTACIONÁRIA (p <= 0.05)")
        return False

def aplicar_transformacoes(serie):
    """Aplica transformações para tornar a série estacionária"""
    print("\n=== APLICANDO TRANSFORMAÇÕES ===")
    
    # Primeira diferença
    serie_diff = serie.diff().dropna()
    
    # Visualizar série diferenciada
    fig, axes = plt.subplots(2, 1, figsize=(14, 10))
    
    # Série original
    axes[0].plot(serie.index, serie, linewidth=2, color='#1f77b4')
    axes[0].set_title('Série Original - Preço do Ethereum', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Data', fontsize=12)
    axes[0].set_ylabel('Preço (USD)', fontsize=12)
    axes[0].grid(True, alpha=0.3)
    axes[0].xaxis.set_major_formatter(mdates.DateFormatter('%d/%m/%Y'))
    axes[0].tick_params(axis='x', rotation=45)
    
    # Série diferenciada
    axes[1].plot(serie_diff.index, serie_diff, linewidth=2, color='#ff7f0e')
    axes[1].set_title('Série Diferenciada (1ª Diferença)', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Data', fontsize=12)
    axes[1].set_ylabel('Variação do Preço (USD)', fontsize=12)
    axes[1].grid(True, alpha=0.3)
    axes[1].axhline(y=0, color='red', linestyle='--', alpha=0.5)
    axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%d/%m/%Y'))
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('grafico_serie_diferenciada.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico da série diferenciada salvo: grafico_serie_diferenciada.png")
    plt.close()
    
    # Correlograma da série diferenciada
    fig, axes = plt.subplots(2, 1, figsize=(14, 10))
    
    plot_acf(serie_diff, lags=30, ax=axes[0], alpha=0.05)
    axes[0].set_title('FAC - Série Diferenciada', fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Defasagem', fontsize=12)
    axes[0].set_ylabel('Autocorrelação', fontsize=12)
    axes[0].grid(True, alpha=0.3)
    
    plot_pacf(serie_diff, lags=30, ax=axes[1], alpha=0.05, method='ywm')
    axes[1].set_title('FACP - Série Diferenciada', fontsize=14, fontweight='bold')
    axes[1].set_xlabel('Defasagem', fontsize=12)
    axes[1].set_ylabel('Autocorrelação Parcial', fontsize=12)
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('grafico_correlograma_diferenciada.png', dpi=300, bbox_inches='tight')
    print("✓ Gráfico do correlograma da série diferenciada salvo: grafico_correlograma_diferenciada.png")
    plt.close()
    
    return serie_diff

def salvar_resultados(resultados):
    """Salva resultados em arquivo de texto"""
    with open('resultados_testes.txt', 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("RESULTADOS DOS TESTES DE ESTACIONARIEDADE\n")
        f.write("Trabalho de Econometria - Séries Temporais\n")
        f.write("Série: Preço do Ethereum (ETH/USD)\n")
        f.write("=" * 80 + "\n\n")
        
        for resultado in resultados:
            f.write(resultado + "\n")
    
    print("\n✓ Resultados salvos em: resultados_testes.txt")

def main():
    """Função principal"""
    print("=" * 80)
    print("ANÁLISE ECONOMÉTRICA DE SÉRIES TEMPORAIS")
    print("Série: Preço do Ethereum (ETH/USD)")
    print("Período: Últimos 3 meses")
    print("=" * 80)
    
    # Carregar dados
    df = carregar_dados()
    print(f"\nDados carregados: {len(df)} observações")
    print(f"Período: {df.index[0].strftime('%d/%m/%Y')} a {df.index[-1].strftime('%d/%m/%Y')}")
    
    # 3.1. Visualização da Série
    serie = visualizar_serie(df)
    
    # 3.2. Análise do Correlograma
    analisar_correlograma(serie)
    
    # 3.3. Testes de Estacionariedade
    print("\n=== 3.3. TESTES DE ESTACIONARIEDADE ===")
    
    resultados = []
    
    # Testes na série original
    print("\n" + "=" * 80)
    print("TESTES NA SÉRIE ORIGINAL")
    print("=" * 80)
    
    adf_original = teste_dickey_fuller(serie, "Série Original")
    kpss_original = teste_kpss(serie, "Série Original")
    
    # Se não for estacionária, aplicar transformações
    if not adf_original or not kpss_original:
        print("\n" + "=" * 80)
        print("A série original não é estacionária. Aplicando primeira diferença...")
        print("=" * 80)
        
        serie_diff = aplicar_transformacoes(serie)
        
        print("\n" + "=" * 80)
        print("TESTES NA SÉRIE DIFERENCIADA")
        print("=" * 80)
        
        adf_diff = teste_dickey_fuller(serie_diff, "Série Diferenciada")
        kpss_diff = teste_kpss(serie_diff, "Série Diferenciada")
    
    print("\n" + "=" * 80)
    print("ANÁLISE CONCLUÍDA COM SUCESSO!")
    print("=" * 80)
    print("\nArquivos gerados:")
    print("  - grafico_serie_temporal.png")
    print("  - grafico_correlograma.png")
    print("  - grafico_serie_diferenciada.png")
    print("  - grafico_correlograma_diferenciada.png")

if __name__ == "__main__":
    main()
