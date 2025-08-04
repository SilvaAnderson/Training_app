import streamlit as st
import datetime
import os
import json

# Função para gerar o próximo ID incremental
def get_next_request_id():
    id_file = 'request_id.json'
    if os.path.exists(id_file):
        with open(id_file, 'r') as f:
            data = json.load(f)
            last_id = data.get('last_id', 0)
    else:
        last_id = 0
    next_id = last_id + 1
    with open(id_file, 'w') as f:
        json.dump({'last_id': next_id}, f)
    return f"MT_{next_id:03d}"

st.title('Matriz de Treinamentos - Requisição')

with st.form('training_matrix_form'):
    nome = st.text_input('Nome do Funcionário')
    setor = st.text_input('Setor')
    matricula = st.text_input('Matrícula')
    procedimento = st.text_input('Procedimento')
    acao = st.selectbox('Tipo de Ação', ['Inclusão', 'Alteração', 'Exclusão'])
    submitted = st.form_submit_button('Enviar')

if submitted:
    req_id = get_next_request_id()
    data_requisicao = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    st.success(f'Requisição registrada com sucesso!')
    st.write(f'**ID da Requisição:** {req_id}')
    st.write(f'**Data da Requisição:** {data_requisicao}')
    st.write(f'**Nome:** {nome}')
    st.write(f'**Setor:** {setor}')
    st.write(f'**Matrícula:** {matricula}')
    st.write(f'**Procedimento:** {procedimento}')
    st.write(f'**Ação:** {acao}')

    # Opcional: salvar requisições em arquivo
    req_data = {
        'id': req_id,
        'data': data_requisicao,
        'nome': nome,
        'setor': setor,
        'matricula': matricula,
        'procedimento': procedimento,
        'acao': acao
    }
    with open('requisicoes.json', 'a', encoding='utf-8') as f:
        f.write(json.dumps(req_data, ensure_ascii=False) + '\n')
