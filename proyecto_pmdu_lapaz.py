#Importamos las bibliotecas
import pandas as pd
import matplotlib.pyplot as plt

#Cargamos el conjunto de datos
censo_bcs= pd.read_csv("data/censo_bcs_2020.csv")

#========EXPLORACIÓN INICIAL==========
#Exploracion general del conjunto de datos
print(censo_bcs.head())
print(censo_bcs.shape)
print(censo_bcs.columns)
censo_bcs.info()

#========LIMPIEZA=============
#Debido a que el dataset contiene demasiadas columnas, vamos a filtrar por POB (población)
print(censo_bcs.filter(regex= "POB").columns)
print(censo_bcs.filter(regex= "LOC").columns)

#Identificamos los municipios del dataset
print(censo_bcs["NOM_MUN"].unique())

#Filtramos únicamente la información de La Paz
censo_lapaz= censo_bcs[censo_bcs["NOM_MUN"]=="La Paz"]
print(censo_lapaz)

#Exploramos las localidades que existen dentro del municipio de La Paz
print(censo_lapaz["NOM_LOC"].head(20))

#LOCALIDAD Y POB TOTAL
print(censo_lapaz[["NOM_LOC", "POBTOT"]].head(20))

#Eliminamos "Total del Municipio"
censo_lapaz= censo_lapaz[censo_lapaz["NOM_LOC"]!="Total del Municipio"]
print(censo_lapaz)

#Ordenamos las localidades de mayor a menor población
print(censo_lapaz.sort_values("POBTOT", ascending=False)[["NOM_LOC", "POBTOT"]].head(10))
#Obtenemos la población de La Paz
pob_lapaz= censo_lapaz[censo_lapaz["NOM_LOC"]== "La Paz"]["POBTOT"].iloc[0]
print(pob_lapaz)

#=======INDICADORES DEMOGRÁFICOS DEL MUNICIPIO DE LORETO========
#Calculamos la población total del municipio
poblacion_total= censo_lapaz["POBTOT"].sum()
print(poblacion_total)

#En porcentaje cuánta gente vive en La Paz (cabecera)
porcentaje_lapaz= (pob_lapaz/poblacion_total)*100
print(round(porcentaje_lapaz,2))
#Aquí nos dimos cuenta que más del 84% de la población se concentra en La Paz (cabecera)

#Que localidades cuenta con 2500 o más habitantes y por ende se consideran "urbanas" por INEGI
localidades_urbanas= censo_lapaz[censo_lapaz["POBTOT"]>=2500]
print("Localidades urbanas")
print(localidades_urbanas[["NOM_LOC", "POBTOT"]])
#Que localidades cuentan con menos de 2500 habitantes y por ende se consideran "rurales" por INEGI
localidades_rurales= censo_lapaz[censo_lapaz["POBTOT"]<2500]
print("Localidades rurales")
print(localidades_rurales[["NOM_LOC", "POBTOT"]])

#Eliminamos registros que no representan datos sobre localidades reales:
localidades_rurales= localidades_rurales[localidades_rurales["NOM_LOC"]!="Localidades de una vivienda"]
localidades_rurales= localidades_rurales[localidades_rurales["NOM_LOC"]!="Localidades de dos viviendas"]
print("Localidades rurales filtradas")
print(localidades_rurales[["NOM_LOC", "POBTOT"]])

#Cuánta gente vive en zona urbana?
poblacion_urbana= localidades_urbanas["POBTOT"].sum()
print(poblacion_urbana)
#En porcentaje:
porcentaje_poblacion_urbana= (poblacion_urbana/poblacion_total)*100
print(round(porcentaje_poblacion_urbana,2))

#Cuánta gente vive en zona rural
poblacion_rural= localidades_rurales["POBTOT"].sum()
print(poblacion_rural)
#En porcentaje:
porcentaje_poblacion_rural= (poblacion_rural/poblacion_total)*100
print(round(porcentaje_poblacion_rural,2))

#=======DIAGNÓSTICO Y ESTRUCTURA TERRITORIAL DEL MUNICIPIO DE LA PAZ =====
#======DISTRIBUCIÓN DEL NÚMERO DE LOCALIDADES DEL MUNICIPIO ENTRE ZONAS URBANAS Y RURALES====
cantidad_localidades_urbanas= localidades_urbanas.shape[0]
print(cantidad_localidades_urbanas)
cantidad_localidades_rurales= localidades_rurales.shape[0]
print(cantidad_localidades_rurales)
#Para el diagnóstico construimos nuevos DataFrames independientes
#Usamos .copy() para evitar modificar accidentalmente el DataFrame original
urbanas_diagnostico= localidades_urbanas.copy()
rurales_diagnostico= localidades_rurales.copy()
#Nos quedamos con las columnas que utilizaremos
urbanas_diagnostico= urbanas_diagnostico[["NOM_LOC", "POBTOT"]]
rurales_diagnostico= rurales_diagnostico[["NOM_LOC", "POBTOT"]]
#Agregamos una columna que identifica el tipo de localidad (Urbana o Rural)
urbanas_diagnostico["Tipo"]= "Urbana"
rurales_diagnostico["Tipo"]= "Rural"
#Unimos ambos Dataframe
diagnostico_lapaz_localidades= pd.concat([urbanas_diagnostico, rurales_diagnostico])
print(diagnostico_lapaz_localidades.shape)
print(diagnostico_lapaz_localidades.head(10))

#Calculamos el promedio de habitantes, AGRUPANDO por tipo (Urbana y Rural)
promedio_habitantes= diagnostico_lapaz_localidades.groupby("Tipo")["POBTOT"].mean()
print(promedio_habitantes)

#Definimos los intervalos de población con base en la clasificacion de INEGI
bins = [0,249, 499, 999, 2499, 4999, 9999, 14999, 29999, 49999, float("inf")]
#Definimos las etiquetas correspondientes a cada intervalo de población
labels= ["1-249", "250-499", "500-999", "1000-2499", "2500-4999", "5000-9999", "10000-14999", "15000-29999","30000-49999", "50000 y más"]

diagnostico_lapaz_localidades["Rango_población"]= pd.cut(diagnostico_lapaz_localidades["POBTOT"], bins= bins, labels=labels, right=True, include_lowest=True)
print(diagnostico_lapaz_localidades.head(20))

#Cantidad de localidades por rango de población
cantidad_localidades_por_rango= diagnostico_lapaz_localidades.groupby("Rango_población")["POBTOT"].count()
print(cantidad_localidades_por_rango)

#========VISUALIZACIÓN============
#GRÁFICA 1
#==== Distribución del número de localidades acorde a su clasificación (Urbana, Rural)====
categorias= ["Urbanas", "Rurales"]
cantidades = [cantidad_localidades_urbanas, cantidad_localidades_rurales]

plt.bar(categorias, cantidades)
plt.title("Número de localidades urbanas y rurales en La Paz")
plt.xlabel("Tipo de localidad")
plt.ylabel("Número de localidades")

barras= plt.bar(categorias, cantidades, color= "steelblue")
for barra in barras:
    plt.text(barra.get_x() + barra.get_width()/2, barra.get_height(), barra.get_height(), ha= "center")
plt.savefig("graficas/grafica_1.png")
plt.show()

#GRÁFICA 2
#==== Distribución de la población urbana y rural========
categorias= ["Urbanas", "Rurales"]
cantidades= [poblacion_urbana, poblacion_rural]

plt.bar(categorias, cantidades)
plt.title("Distribución de la población en las zonas urbanas y rurales")
plt.xlabel("Tipo de localidad")
plt.ylabel("Número de habitantes")

barras= plt.bar(categorias, cantidades, color= "forestgreen")
for barra in barras:
    plt.text(barra.get_x() + barra.get_width()/2, barra.get_height(), barra.get_height(), ha= "center")
plt.savefig("graficas/grafica_2.png")
plt.show()

#GRÁFICA 3
#Obtenemos las categorias y el número de localidades por rango de población
categorias = cantidad_localidades_por_rango.index
cantidades= cantidad_localidades_por_rango.values

plt.bar(categorias, cantidades)
plt.title("Número de localidades por rango de población")
plt.xlabel("Rango de población")
plt.ylabel("Número de localidades")

barras= plt.bar(categorias, cantidades, color= "tomato")
for barra in barras:
    plt.text(barra.get_x() + barra.get_width()/2, barra.get_height(), barra.get_height(), ha="center")
plt.savefig("graficas/grafica_3.png")
plt.show()

