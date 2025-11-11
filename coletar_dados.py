#!/usr/bin/env python3
"""
Script para coletar dados históricos do Ethereum (ETH-USD)
Período: últimos 3 meses
"""

import sys
sys.path.append('/opt/.manus/.sandbox-runtime')
from data_api import ApiClient
import json
import pandas as pd
from datetime import datetime

def coletar_dados_eth():
    """
    Coleta dados históricos do ETH-USD dos últimos 3 meses
    """
    client = ApiClient()
    
    print("Coletando dados do Ethereum (ETH-USD)...")
    
    try:
        # Chamar API para obter dados do ETH-USD
        response = client.call_api('YahooFinance/get_stock_chart', query={
            'symbol': 'ETH-USD',        # Símbolo do Ethereum em USD
            'region': 'US',             # Região
            'interval': '1d',           # Intervalo diário
            'range': '3mo',             # Últimos 3 meses
            'includeAdjustedClose': True
        })
        
        if response and 'chart' in response and 'result' in response['chart']:
            result = response['chart']['result'][0]
            meta = result['meta']
            
            print(f"\n--- Informações do Ethereum ---")
            print(f"Símbolo: {meta['symbol']}")
            print(f"Moeda: {meta['currency']}")
            print(f"Preço atual: ${meta['regularMarketPrice']:.2f}")
            
            # Extrair dados de preço
            timestamps = result['timestamp']
            quotes = result['indicators']['quote'][0]
            
            # Criar DataFrame
            data = []
            for i in range(len(timestamps)):
                date = datetime.fromtimestamp(timestamps[i]).strftime('%Y-%m-%d')
                open_price = quotes['open'][i] if quotes['open'][i] else None
                high_price = quotes['high'][i] if quotes['high'][i] else None
                low_price = quotes['low'][i] if quotes['low'][i] else None
                close_price = quotes['close'][i] if quotes['close'][i] else None
                volume = quotes['volume'][i] if quotes['volume'][i] else None
                
                data.append({
                    'Data': date,
                    'Abertura': open_price,
                    'Maxima': high_price,
                    'Minima': low_price,
                    'Fechamento': close_price,
                    'Volume': volume
                })
            
            df = pd.DataFrame(data)
            
            # Remover linhas com valores nulos
            df = df.dropna()
            
            # Salvar em CSV
            df.to_csv('dados_eth_usd.csv', index=False)
            print(f"\nDados salvos em 'dados_eth_usd.csv'")
            print(f"Total de observações: {len(df)}")
            print(f"\nPrimeiras 5 linhas:")
            print(df.head())
            print(f"\nÚltimas 5 linhas:")
            print(df.tail())
            
            # Estatísticas descritivas
            print(f"\n--- Estatísticas Descritivas ---")
            print(df[['Abertura', 'Maxima', 'Minima', 'Fechamento', 'Volume']].describe())
            
            return True
            
        else:
            print("Erro: Nenhum dado encontrado na resposta")
            return False
            
    except Exception as e:
        print(f"Erro ao coletar dados: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = coletar_dados_eth()
    if success:
        print("\n✓ Coleta de dados concluída com sucesso!")
    else:
        print("\n✗ Falha na coleta de dados")
        sys.exit(1)
