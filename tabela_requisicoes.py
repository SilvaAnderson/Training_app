import streamlit as st
import pandas as pd
import datetime
import os
import json
from io import StringIO

st.set_page_config(layout="wide")

st.title('Tabela de Requisições - Matriz de Treinamentos')

# Carregar requisições do arquivo
req_file = 'requisicoes.json'
if os.path.exists(req_file):
    with open(req_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        data = [json.loads(line) for line in lines if line.strip()]
else:
    data = []

# Adicionar colunas de Prazo e Status
for req in data:
    data_req = datetime.datetime.strptime(req['data'], '%d/%m/%Y %H:%M:%S')
    prazo = data_req + datetime.timedelta(days=14)
    req['prazo'] = prazo.strftime('%d/%m/%Y')
    if 'status' not in req:
        req['status'] = 'Aberto'

# Converter para DataFrame
if data:
    df = pd.DataFrame(data)
else:
    df = pd.DataFrame(columns=['id','data','nome','setor','matricula','procedimento','acao','prazo','status'])

# Edição de linhas
if not df.empty:
    # Filtrar apenas requisições abertas
    df_abertas = df[df['status'] == 'Aberto']
    if not df_abertas.empty:
        edit_idx = st.selectbox(
            'Selecione a requisição para editar',
            options=df_abertas.index,
            format_func=lambda i: df_abertas.loc[i, 'id']
        )
        with st.expander('Editar Requisição'):
            col1, col2, col3 = st.columns(3)
            with col1:
                nome = st.text_input('Nome do Funcionário', value=df.loc[edit_idx, 'nome'], key='edit_nome')
                setor = st.text_input('Setor', value=df.loc[edit_idx, 'setor'], key='edit_setor')
                matricula = st.text_input('Matrícula', value=df.loc[edit_idx, 'matricula'], key='edit_matricula')
            with col2:
                procedimento = st.text_input('Procedimento', value=df.loc[edit_idx, 'procedimento'], key='edit_procedimento')
                opcoes_acao = ['Inclusão', 'Alteração', 'Exclusão']
                valor_acao = df.loc[edit_idx, 'acao'] if df.loc[edit_idx, 'acao'] in opcoes_acao else opcoes_acao[0]
                acao = st.selectbox('Tipo de Ação', opcoes_acao, index=opcoes_acao.index(valor_acao), key='edit_acao')
                opcoes_status = ['Aberto', 'Fechado', 'Cancelado']
                valor_status = df.loc[edit_idx, 'status'] if df.loc[edit_idx, 'status'] in opcoes_status else opcoes_status[0]
                status = st.selectbox('Status', opcoes_status, index=opcoes_status.index(valor_status), key='edit_status')
            with col3:
                data_req = df.loc[edit_idx, 'data']
                prazo = df.loc[edit_idx, 'prazo']
                st.text(f'Data: {data_req}')
                st.text(f'Prazo: {prazo}')
            if st.button('Salvar Alterações'):
                df.at[edit_idx, 'nome'] = nome
                df.at[edit_idx, 'setor'] = setor
                df.at[edit_idx, 'matricula'] = matricula
                df.at[edit_idx, 'procedimento'] = procedimento
                df.at[edit_idx, 'acao'] = acao
                df.at[edit_idx, 'status'] = status
                # Atualizar arquivo
                with open(req_file, 'w', encoding='utf-8') as f:
                    for _, row in df.iterrows():
                        f.write(json.dumps(row.to_dict(), ensure_ascii=False) + '\n')
                st.success('Alterações salvas com sucesso!')
    else:
        st.info('Não há requisições abertas para editar.')

# Exibir tabela ocupando 100% da tela
st.dataframe(df, use_container_width=True)

# Exportar para CSV
csv = df.to_csv(index=False, sep=';', encoding='utf-8')
st.download_button('Exportar para CSV', data=csv, file_name='tabela_requisicoes.csv', mime='text/csv')
