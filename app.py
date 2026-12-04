import streamlit as st
import pandas as pd
import numpy as np 
import altair as alt
from datetime import date, timedelta
import openpyxl as im 

#titulo de la aplicacion 
st.set_page_config(page_title="Portafolio de inversion",layout="wide")
st.title("evolucion de activos en portafolio")

#Panel lateral
st.sidebar.header("Portafolio")
entrada_tickers = st.sidebar.text_input("Tickers",value="SOXX,IW,ILF")

#Separar los tickers ingresados 
Tickers = []
for ticker in entrada_tickers:
    ticker = ticker.strip().upper()
    if ticker != "" and ticker not in Tickers:
        Tickers.append(ticker)

#ingresar pasos de tickers
entrada_pasos = st.sidebar.text_input("Pesos",value="50,30,20")

#separar los pasos ingresados
Pesos = []
try:
    for peso in entrada_pasos.split(","):
       pesos.append(float(peso.strip()))
except ValueError:
 pesos = [] 
 st.sidebar.error("ingresa valores numericos separados por comas")

 #seleccionar rango de fechas 
 fecha_inicio = st.sidebar.date_input("Fecha de inicio",value=date(2024,1,1))
 fecha_termino = st.sidebar.date_input("Fecha de termino",value=date.today())

 descargar = st.sidebar.button("Descargar datos")
 if not descargar:
    st.info("configura la cartera antes de descargar")
    st.stop()

#conectar con yahoo finance 
datos = yf.download(Tickers,start=fecha_inicio,end=fecha_termino,auto_adjust=False)
if datos.empty:
    st.warning ("no hay fechas con precios disponibles")
    st.stop()

precios = datos['Close'][Tickers].dropna()
if precios.empty:
    st.warning('No hay fechas con precios disponibles')
    st.stop()

#calcular evolucion de cartera modelo 
precios_relativos = precios / precios.iloc[0]
valores_activos = precios_relativos * Pesos
valor_portafolio = valores_activos.sum(axis=1)
retorno_portafolio = (valor_portafolio/valor_portafolio.iloc[0] - 1)*100

#grafico de precios 
st.subheader('precios de cierre')



