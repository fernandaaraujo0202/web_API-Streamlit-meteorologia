import requests
import os
import streamlit as st
from dotenv import load_dotenv
from datetime import datetime


# Configurações

st.set_page_config(page_title="Clima", page_icon="⛈️")
load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "http://api.weatherapi.com/v1"


# Campo de busca

def buscar_dados(metodo, cidade, params_extras=None):
    params = {"key": API_KEY, "q": cidade, "lang": "pt"}

    if not cidade:
        return None
    if params_extras:
        params.update(params_extras)

    try:
        response = requests.get(f"{BASE_URL}/{metodo}", params=params)
        response.raise_for_status()
        return response.json()

    except:
        st.error("Erro ao conectar com o serviço de meteorologia")
        return None

# Funções de requerimentos


def mostrar_temperatura(cidade):
    dados = buscar_dados("current.json", cidade)
    if dados:
        temp = dados["current"]["temp_c"]
        st.metric(
            label=f"Em {cidade} os termômetros registram:", value=f"{temp}°C")


def mostrar_previsao(cidade):
    data = st.date_input("Escolha a data")
    if data:
        dados = buscar_dados("forecast.json", cidade, {"dt": str(data)})
        if dados:
            forecast_lista = dados.get("forecast", {}).get("forecastday", [])

            if forecast_lista:
                dia = forecast_lista[0]["day"]
                st.info(
                    f"Previsão de **{dia['condition']['text']}** com média de **{dia['avgtemp_c']}°C**")
            else:
                st.warning("Não encontrei dados de previsão para esta data")


def mostrar_alertas(cidade):
    dados = buscar_dados("alerts.json", cidade)
    if dados:
        alertas = dados.get("alerts", {}).get("alert", [])

        if not alertas:
            st.success("Sem alertas por enquanto")

        for a in alertas:
            with st.expander(f"⚠️ {a.get('event')}"):
                st.write(a.get('desc'))


def mostrar_fuso(cidade):
    dados = buscar_dados("timezone.json", cidade)
    if dados:
        hora = dados["location"]["localtime"].split(" ")[1]
        st.write(f"Relógios em {cidade} marcam: **{hora}**")

# Comandos


mapa_funcoes = {
    "Temperatura Atual": mostrar_temperatura,
    "Previsão para um dia futuro": mostrar_previsao,
    "Alertas": mostrar_alertas,
    "Fuso Horário": mostrar_fuso
}

# Interface

st.title("Weather Dispatcher")

cidade_input = st.text_input("Cidade:")
escolha = st.selectbox("O que deseja saber?", [
                       "Selecione..."] + list(mapa_funcoes.keys()))

if cidade_input and escolha in mapa_funcoes:
    mapa_funcoes[escolha](cidade_input)
