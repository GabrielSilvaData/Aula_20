import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ENDERECO_DADOS ='https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

# obtendo os dados
try:
    print('Obtendo os dados...')
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='latin1')
    
    # delimitando por cisp, roubo_veículo e recuperacao_veículos
    df_veículos = df_ocorrencias[['cisp', 'roubo_veiculo', 'recuperacao_veiculos']]

    # agrupando por cisp e somando os valores de roubo_veiculo e recuperacao_veiculos
    df_veículos = df_veículos.groupby('cisp', as_index=False)[['roubo_veiculo', 'recuperacao_veiculos']].sum()
    
    print(df_veículos)
    print('Dados obtidos com sucesso!')

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()

# Calculando a correlação entre roubo_veiculo e recuperacao_veiculos
try:
    
    correlacao = np.corrcoef(df_veículos['roubo_veiculo'], df_veículos['recuperacao_veiculos'])[0, 1]
    print(f'Correlação entre roubo de veiculo e recuperaçao: {correlacao}')

# plotando o gráfico de dispersão
    plt.scatter(df_veículos['roubo_veiculo'], df_veículos['recuperacao_veiculos'])
    plt.title(f'Correlação: {correlacao:.2f}')
    plt.xlabel('Roubo de Veículos')
    plt.ylabel('Recuperação de Veículos')
    plt.show()


except Exception as e:
    print(f'Erro ao calcular a correlação: {e}')
    exit()
