import json
import pandas as pd
from datetime import datetime



class Dados:

    def __init__(self, path_json, path_csv, path_saida):
        self.path_json = path_json
        self.path_csv = path_csv
        self.path_saida = path_saida
        self.df_json = self.ler_json()
        self.df_csv = self.ler_csv()
        self.df_final = self.concat()
    
    
    def ler_json(self):
        #lendo o arquivo json
        with open(self.path_json, 'r') as file:
            dados_json = json.load(file)
        df = pd.DataFrame(dados_json)
        #normalizando o nome das colunas
        df.rename(columns={
            'Nome do Produto': 'Nome do Item',
            'Categoria do Produto': 'Classificação do Produto',
            'Preço do Produto (R$)': 'Valor em Reais (R$)',
            'Quantidade em Estoque': 'Quantidade em Estoque',
            'Filial': 'Nome da Loja'
        }, inplace=True)
        return df
    
    def ler_csv(self):
        #lendo arquivo csv
        df = pd.read_csv(self.path_csv, sep=',')
        return df

    def concat (self):
        df_final = pd.concat([self.df_json, self.df_csv], ignore_index=True)
        return df_final
    
    def conv_data_type (self):
        #ajuste no datatype da coluna 'data da venda'
        #método não precisa ter um retorno, ajusta direto na memória
        self.df_final['Data da Venda'] = pd.to_datetime(self.df_final['Data da Venda'])

    def add_col_ano_mes (self):
        #adiciona a coluna ano_mes
        #método não precisa ter um retorno, ajusta direto na memória
        self.df_final['ano_mes'] = self.df_final['Data da Venda'].dt.strftime('%Y-%m')


    def ajuste_filiais (self):
        #ajustando nome das filiais
        #método sem retorno
        mapa_lojas ={
        'Filial 7': 'Loja CE', 
        'Filial 8':'Loja PR', 
        'Filial 10':'Loja RN', 
        'Filial 4':'Loja RS', 
        'Filial 9':'Loja ES',
        'Filial 3':'Loja MG', 
        'Filial 6':'Loja DF', 
        'Filial 2':'Loja RJ', 
        'Filial 1':'Loja SP', 
        'Filial 5':'Loja BA'
        }
        self.df_final['Nome da Loja'] = self.df_final['Nome da Loja'].map(mapa_lojas).str.strip()

    def extrair_dados(self):
        agora = datetime.now().strftime("%Y_%m_%d")
        file_name = 'mesclado_' + agora + '.csv'
        self.df_final.to_csv(self.path_saida + file_name, index=False, sep=';')
        print('dados extraidos com sucesso')

