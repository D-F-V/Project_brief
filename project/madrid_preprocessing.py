
import numpy as np
import pandas as pd

def limpiar_entradas(datos):

    df = datos.copy()

    # Detección de dormitorios inconsistentes
    dormitorios_invalidos = (
        (df["ROOMNUMBER"] > 0) &
        (
            df["CONSTRUCTEDAREA"] /
            df["ROOMNUMBER"].replace(0, np.nan) < 5
        )
    )

    df.loc[dormitorios_invalidos, "ROOMNUMBER"] = np.nan

    # Anomalía geográfica identificada en los datos históricos
    if {"ASSETID", "PERIOD"}.issubset(df.columns):

        geografia_invalida = (
            (df["ASSETID"] == "A7501251371917084834") &
            (df["PERIOD"] == 201806)
        )

        columnas_geograficas = [
            "DISTANCE_TO_CITY_CENTER",
            "DISTANCE_TO_METRO",
            "DISTANCE_TO_CASTELLANA",
            "LONGITUDE",
            "LATITUDE"
        ]

        columnas_disponibles = [
            columna for columna in columnas_geograficas
            if columna in df.columns
        ]

        df.loc[
            geografia_invalida,
            columnas_disponibles
        ] = np.nan

    return df
