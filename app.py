import streamlit as st
import numpy as np

st.title("Python for Analytics Ed. 65")
st.sidebar.image("dmc.png",width=200)

st.sidebar.title("Parámetros")
st.write("Elaborado por:Hernán Flores Uzuriaga")
st.image("python.png",width=300)

modulo = st.sidebar.selectbox("Seleccione un modulo", ["Listas","Arreglos", "Funciones","POO"])
if modulo == "Listas":

  inicio_lista = st.number_input("ingrese Valor Inicial del rango de su lista",value=0)
  fin_lista = st.number_input("ingrese el Valor final del rango de su lista",value=10)
  lista = list(range(inicio_lista,fin_lista))
  st.write(lista)
elif modulo == "Arreglos":
  st.write("Se encuentra en el módulo de arreglos")
  inicio_arreglo = st.number_input("ingrese Valor Inicial del rango de su arreglo",min_value = 0 , max_value=100, value=0)
  fin_arreglo = st.number_input("ingrese el Valor final del rango de su arreglo",min_value = 0 , max_value=100, value=0)
  step_arreglo = st.slider("Seleccionar el step de su arreglo", min_value=0,max_value=10,value=10)
  arreglo = np.arange(inicio_arreglo,fin_arreglo)
  st.write(arreglo)

  
elif modulo == "Funciones":
  st.write("Se encuentra en el módulo de Funciones")

elif modulo == "POO":
  st.write("Se encuentra en el módulo de Programación Orientada a Objetos")
  
