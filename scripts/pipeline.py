
#importando a classe e bibliotecas
from process_data_class import Dados
import pandas as pd


#diretório dos arquivos CSV e JSON
path_json = 'data_raw/dados_empresaA.json'
path_csv = 'data_raw/dados_empresaB.csv'
path_saida = 'data_processed/'


#Leitura dos dados
obj = Dados(path_json, path_csv, path_saida)

#validação
print(f'qtde. linhas csv: {obj.df_csv.shape[0]}. qtde. linhas json: {obj.df_json.shape[0]}.soma de linhas: {obj.df_json.shape[0] + obj.df_csv.shape[0]}')
print(f'qtde. linhas bases concatenadas: {obj.df_final.shape[0]}')


#transformação de dados

#ajusta data type da coluna 'data da venda'
obj.conv_data_type()

#inseri a coluna 'ano_mes'
obj.add_col_ano_mes()

#traduz os nomes das filiais
obj.ajuste_filiais()


#gerando arquivo final
obj.extrair_dados()
