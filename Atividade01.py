import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ENDERECO_DADOS ='https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

# obtendo os dados
try:
    print('Obtendo os dados...')
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='latin1')

    # delimitando por  ocorrências de lesão corporal dolosa e as lesões corporais seguida de morte
    df_lesoes = df_ocorrencias[['cisp', 'lesao_corp_dolosa', 'lesao_corp_morte']]
    
    # agrupando por ocorrências de lesão corporal dolosa e as lesões corporais seguida de morte
    df_lesoes = df_lesoes.groupby('cisp', as_index=False)[['lesao_corp_dolosa', 'lesao_corp_morte']].sum()
    
    print(df_lesoes)
    print('Dados obtidos com Sucesso !')

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()

# Calculando a correlação entre lesão corporal dolosa e lesão corporal seguida de morte

try:
    correlacao = np.corrcoef(df_lesoes['lesao_corp_dolosa'], df_lesoes['lesao_corp_morte'])[0, 1]
    print(f'Correlação entre lesão corporal dolosa e lesão corporal seguida de morte: {correlacao}')

# plotando o gráfico de dispersão
    plt.scatter(df_lesoes['lesao_corp_dolosa'], df_lesoes['lesao_corp_morte'])
    plt.title(f'Correlação: {correlacao:.2f}')
    plt.xlabel('lesao_corp_dolosa')
    plt.ylabel('lesao_corp_morte')
    plt.show()

except Exception as e:
    print(f'Erro ao calcular a correlação: {e}')
    exit()




