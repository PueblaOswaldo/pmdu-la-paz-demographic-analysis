# Análisis Demográfico del municipio de La Paz, Baja California Sur

## Objetivo del proyecto
Analizar la distribución territorial y demográfica de las localidades del municipio de La Paz, Baja California Sur, utilizando datos del Censo de Población y Vivienda del INEGI con el propósito de generar indicadores que apoyen en la elaboración de instrumentos de planeación territorial, como el Plan Municipal de Desarrollo Urbano (PMDU).

## Tecnologías utilizadas
-Python
-Pandas
-Matplotlib
-VS Code

## Preguntas de negocio
Este análisis busca responder a las siguientes preguntas de negocio planteadas:

1. ¿Qué porcentaje de la población del municipio se concentra en La Paz (cabecera municipal)?
2. ¿Cuál es la distribución de la población entre localidades urbanas y rurales?
3. ¿Cuántas localidades urbanas y rurales existen dentro del municipio?
4. ¿Cómo se distribuyen las localidades de acuerdo con su tamaño poblacional, utilizando la clasificación propuesta por INEGI?

## Metodología
Para responder a las preguntas de negocio, se siguió la siguiente metodología:

Se importó y exploró el conjunto de datos del Censo de Población y Vivienda del INEGI para identificar su estructura y las variables de interés para el proyecto. Filtramos la información correspondiente en este caso para el municipio de La Paz, Baja California Sur. Se llevó a cabo el proceso de limpieza de los datos, eliminando registros que no representaban localidades reales como "Total del Municipio, y "Localidades de una o dos viviendas". Se calcularon indicadores demográficos como población total, porcentaje de población concentrada en la cabecera municipal, y distribución de la población entre localidades urbanas y rurales. Las localidades se clasificaron en urbanas y rurales conforme al criterio oficial del INEGI (2,500 habitantes). Posteriormente, cada localidad fue clasificada por rangos de población utilizando los intervalos establecidos igualmente por INEGI, con el fin de analizar el grado de concentración y dispersión territorial. Finalmente, los resultados fueron presentados mediante visualización de datos elaborados con Matplotlib para facilitar su interpretación.

## Resultados principales
* El municipio de La Paz cuenta con una población aproximada de 295,028 habitantes.
* La cabecera municipal (La Paz) concentra aproximadamente 84.79% de toda la población del municipio.
* Existen únicamente 5 localidades urbanas, mientras que se identifican 1,013 localidades rurales, evidenciando una estructura territorial altamente dispersa.
* Aproximadamente 91.80% de la población reside en localidades urbanas y únicamente 7.25% habita en localidades rurales.
* La mayor parte de las localidades del municipio (994) posee menos de 250 habitantes, lo que refleja una gran cantidad de pequeños asentamientos distribuidos en el territorio.

## Conclusiones
El presente análisis permitió elaborar un diagnóstico demográfico y territorial del municipio de La Paz utilizando información oficial del Censo de Población y Vivienda 2020 del INEGI. Mediante procesos de exploración, limpieza, transformación y análisis de datos fue posible identificar la distribución de la población, el grado de concentración urbana y la estructura de las localidades que conforman el municipio.

Los resultados muestran que la ciudad de La Paz concentra aproximadamente el 84.79% de la población municipal, consolidándose como el principal centro urbano y administrativo del estado. Asimismo, aunque el municipio cuenta con más de mil localidades rurales, la gran mayoría corresponde a asentamientos muy pequeños, ya que 994 localidades tienen menos de 250 habitantes.

Desde la perspectiva de la planeación territorial, esta configuración evidencia un municipio con una fuerte concentración de población en su cabecera urbana, coexistiendo con una extensa red de pequeñas localidades rurales dispersas. Esta situación representa un reto para la provisión de infraestructura, servicios públicos, equipamiento urbano y conectividad, ya que las estrategias de desarrollo deben atender tanto una ciudad altamente concentrada como numerosos asentamientos de baja densidad.

Finalmente, este proyecto demuestra cómo el uso de Python, Pandas y Matplotlib permite transformar información censal en indicadores útiles para apoyar la toma de decisiones en materia de ordenamiento territorial y desarrollo urbano. Además, al formar parte de una serie de proyectos desarrollados bajo una misma metodología para distintos municipios de Baja California Sur, los resultados facilitan futuras comparaciones regionales y fortalecen la construcción de un portafolio de análisis de datos aplicado al urbanismo.

## Visualizaciones
### Distribución del número de localidades urbanas y rurales
![Gráfica 1](graficas/grafica_1.png)

### Distribución de la población urbana y rural
![Gráfica 2](graficas/grafica_2.png)

### Número de localidades por rango de población
![Gráfica 3](graficas/grafica_3.png)
