import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

try:
    ENDEREÇO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_ocorrencia = pd.read_csv(ENDEREÇO_DADOS, sep= ';', encoding='iso-8859-1')

    df_ocorrencia = df_ocorrencia[['estelionato', 'mes', 'ano']]
    df_ocorrencia['data'] = pd.to_datetime(df_ocorrencia['ano'].astype(str) + '-' +
    df_ocorrencia['mes'].astype(str))
    df_ocorrencia = df_ocorrencia.sort_values('data')
    print(df_ocorrencia)

    array_estelionato = np.array(df_ocorrencia['estelionato'])

    q1 = np.quantile(array_estelionato, .25)
    q2 = np.quantile(array_estelionato, .50)
    q3 = np.quantile(array_estelionato, .75)

    maior = df_ocorrencia.loc[df_ocorrencia["estelionato"].idxmax()]
    menor = df_ocorrencia.loc[df_ocorrencia["estelionato"].idxmin()]
    media_mes = df_ocorrencia.groupby("mes")["estelionato"].mean()

    media = np.mean(array_estelionato)
    mediana = np.median(array_estelionato)

    casos_por_ano = df_ocorrencia.groupby('ano')['estelionato'].sum()

    print('\nTotal de casos por ano')
    print(casos_por_ano)

    print("Maior registro:")
    print(f"{maior['mes']}/{maior['ano']} - {maior['estelionato']} casos")

    print("\nMenor registro:")
    print(f"{menor['mes']}/{menor['ano']} - {menor['estelionato']} casos")

except Exception as e:
    print(f'Erro ao obter dados: {e}')

# try's do painel
try:

    fig, axs = plt.subplots(2, 2, figsize=(12,8))

    # Evolução temporal
    axs[0,0].plot(df_ocorrencia["data"], df_ocorrencia["estelionato"])
    axs[0,0].set_title("Evolução Mensal")

    # Média por mês
    axs[0,1].bar(media_mes.index, media_mes.values)
    axs[0,1].set_title("Média por Mês")

    # Boxplot para ver dispersão
    axs[1,0].boxplot(df_ocorrencia["estelionato"])
    axs[1,0].set_title("Distribuição Geral")

    # Histograma
    axs[1,1].hist(df_ocorrencia["estelionato"], bins=15)
    axs[1,1].set_title("Distribuição dos Registros")

    plt.tight_layout()
    plt.show()


except Exception as e:
    print(f'Erro ao printar painel: {e}')

