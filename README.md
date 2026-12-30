# Project_brief
Proyecto académico de análisis y predicción del precio anunciado de viviendas en Madrid.

Mejoras analíticas

Cuenta los comparables por inmueble. El documento indica que hay 94.815 filas, pero 75.804 ASSETID distintos y muchos identificadores repetidos. Muestra tanto el número de anuncios como el de inmuebles distintos y utiliza este último para medir la cobertura, para que las repeticiones no hagan que una comparación parezca más fiable de lo que es.
Muestra la incertidumbre en cada comparación. Acompaña la mediana de €/m² con el rango intercuartílico (IQR) y el número de inmuebles distintos. Marca los grupos pequeños y considera provisional el umbral de “menos de 30” hasta validarlo. Si no hay suficientes comparables, muestra un aviso en vez de una cifra que parezca concluyente.
Desglosa el rendimiento del modelo por segmentos. La ficha indica una cobertura de incertidumbre general del 80 %, pero de solo 62,65 % en el segmento de precios predichos altos. Muestra el error y la cobertura por rango de precio y zona; señala las predicciones menos fiables o evita generarlas cuando corresponda.
Destaca que los datos son históricos. Los datos corresponden a precios anunciados en 2018, no a precios de compraventa actuales. Indica el periodo en los gráficos y las predicciones, y evita presentarlas como valoraciones actuales.
Haz auditable la limpieza de datos. Registra qué valores se modificaron o excluyeron y por qué, incluidos la anomalía geográfica codificada manualmente y los controles de dormitorios. Añade avisos de calidad para que se vea cuándo los datos faltantes o inusuales afectan una comparación.
Mejoras de usabilidad

Diseña el flujo principal en torno a la decisión prevista: buscar un anuncio → seleccionar inmuebles comparables → revisar la comparación → marcarlo para revisión humana.
Mantén visibles los filtros y criterios de comparación. Muestra cómo cambia el número de inmuebles comparables al modificar los filtros, ofrece una opción clara para restablecerlos y explica por qué cada inmueble se considera comparable.
Facilita pasar del análisis a la acción: incluye una tabla ordenable con el €/m² del anuncio, la mediana de los comparables, la diferencia porcentual y el motivo de revisión. Permite guardar o exportar la selección junto con sus criterios.
Usa avisos claros, como “pocos comparables” o “datos históricos”, y acompaña los gráficos con tablas legibles. Muestra la ubicación de forma aproximada, ya que el documento indica que las coordenadas están perturbadas.

