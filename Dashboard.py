import pandas as pd
import streamlit as st
import plotly.express as px
from datetime import date

dados = pd.read_csv('dados_analisados.csv')
hora = pd.read_csv('HORA.csv')

st.set_page_config(layout='wide')
st.title('ACTIONS TELEVENDAS :chart_with_upwards_trend:')

def color_total(val):
    if val > 130:
        return 'background-color: green; color: white'
    elif val < 130:
        return 'background-color: yellow; color: black'
    else:
        return ''

dados['fecha_accion'] = pd.to_datetime(dados['fecha_accion'], errors='coerce')
hora['DATA'] = pd.to_datetime(hora['DATA'], errors='coerce')

dados = dados.dropna(subset=['fecha_accion'])
hora = hora.dropna(subset=['DATA'])

hoje = date.today()

datas_dados = dados[dados['fecha_accion'].dt.date <= hoje]['fecha_accion'].dt.date.unique()
datas_hora = hora[hora['DATA'].dt.date <= hoje]['DATA'].dt.date.unique()
datas_disponiveis = sorted(set(datas_dados) | set(datas_hora), reverse=True)

opcoes_datas = ['Todas as datas'] + [str(data) for data in datas_disponiveis]

data_selecionada = st.selectbox('📅 Selecione uma data:', opcoes_datas, index=0)

coluna1, coluna2 = st.columns(2)

with coluna1:
    st.header("ACTIONS :pushpin:")

    if data_selecionada == 'Todas as datas':
        dados_filtrados = dados
    else:
        data_filtro = pd.to_datetime(data_selecionada).date()
        dados_filtrados = dados[dados['fecha_accion'].dt.date == data_filtro]

    st.dataframe(
        dados_filtrados.style.applymap(color_total, subset=['Total']),
        use_container_width=True
    )

with coluna2:
    st.header('CRM 💼')

    if data_selecionada == 'Todas as datas':
        hora_filtrada = hora[['NOME', 'GESTIONES', 'DATA']]
    else:
        data_filtro = pd.to_datetime(data_selecionada).date()
        hora_filtrada = hora[hora['DATA'].dt.date == data_filtro][['NOME', 'GESTIONES', 'DATA']]

    st.dataframe(
        hora_filtrada.style.applymap(color_total, subset=['GESTIONES']),
        use_container_width=True
    )
