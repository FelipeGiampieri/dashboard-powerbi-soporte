"""
Limpieza del dataset de tickets de soporte.
Cada paso documenta el problema, la solucion y el impacto en filas.
Objetivo: dejar tickets_soporte.csv sin errores, listo para analizar.
"""
import numpy as np
import pandas as pd

df = pd.read_csv("tickets_soporte.csv")

print("=" * 60)
print(f"FILAS INICIALES: {len(df)}")
print("=" * 60)

# Vista rapida de los datos
print("\n--- HEAD ---")
print(df.head())
print("\n--- INFO ---")
df.info()
print("\n--- DESCRIBE ---")
print(df.describe())
print("\n--- NULOS POR COLUMNA ---")
print(df.isnull().sum())

reporte = []

# ---------------------------------------------------------------
# PASO 1: Duplicados exactos
# ---------------------------------------------------------------
antes = len(df)
df = df.drop_duplicates()
eliminados = antes - len(df)
reporte.append(("Duplicados eliminados", eliminados))
print(f"\n[1] Duplicados eliminados: {eliminados}")

# ---------------------------------------------------------------
# PASO 2: Normalizar texto de 'sede'
# Problema: combinacion de MAYUSCULAS y espacios sobrantes.
# Solucion: strip() + title() para estandarizar a "Sede Norte", etc.
# ---------------------------------------------------------------
antes_unicos = df["sede"].nunique()
df["sede"] = df["sede"].str.strip().str.title()
despues_unicos = df["sede"].nunique()
reporte.append(("Valores unicos de sede antes/despues", f"{antes_unicos} -> {despues_unicos}"))
print(f"\n[2] Sedes unicas normalizadas: {antes_unicos} -> {despues_unicos}")
print("    Valores:", sorted(df["sede"].unique()))

# ---------------------------------------------------------------
# PASO 3: Unificar formato de fechas
# Problema: dos formatos mezclados: YYYY-MM-DD y DD/MM/YYYY.
# Solucion: pd.to_datetime con dayfirst=True detecta ambos;
# luego strftime deja todo en YYYY-MM-DD.
# ---------------------------------------------------------------
antes_tipos = df["fecha"].dtype
df["fecha"] = pd.to_datetime(df["fecha"], format="mixed", dayfirst=True)
afectadas = (df["fecha"].dt.strftime("%Y-%m-%d") != df["fecha"].astype(str)).sum()
reporte.append(("Fechas unificadas a YYYY-MM-DD", len(df)))
print(f"\n[3] Fechas parseadas correctamente. Tipo resultante: {df['fecha'].dtype}")
print(f"    Rango: {df['fecha'].min().date()} a {df['fecha'].max().date()}")

# ---------------------------------------------------------------
# PASO 4: Nulos en 'prioridad' y 'canal'
# Opcion elegida: rellenar con "Desconocido".
# Justificacion: borrar filas implicaria perder tickets validos
# (los conteos de recibidos/resueltos siguen siendo correctos).
# "Desconocido" los mantiene visibles en analisis sin inventar datos.
# ---------------------------------------------------------------
for col in ["prioridad", "canal"]:
    nulos = df[col].isnull().sum()
    df[col] = df[col].fillna("Desconocido")
    reporte.append((f"Nulos en '{col}' rellenados con 'Desconocido'", nulos))
    print(f"\n[4] Nulos en '{col}': {nulos} -> rellenados con 'Desconocido'")

# ---------------------------------------------------------------
# PASO 5: Tiempos de respuesta negativos
# Problema: un tiempo no puede ser negativo (error de carga).
# Solucion: valor absoluto. Asumimos que el signo fue un error
# de tipeo, el tiempo real es la magnitud.
# ---------------------------------------------------------------
negativos = (df["tiempo_respuesta_hs"] < 0).sum()
df["tiempo_respuesta_hs"] = df["tiempo_respuesta_hs"].abs()
reporte.append(("Tiempos de respuesta negativos corregidos (abs)", negativos))
print(f"\n[5] Tiempos negativos corregidos: {negativos}")

# ---------------------------------------------------------------
# PASO 6: Satisfaccion fuera del rango 1-5
# Problema: valores 0 y 6 por error de carga.
# Solucion: reemplazarlos por NaN y luego imputar la mediana
# global (numero entero, mantiene coherencia con la escala 1-5).
# ---------------------------------------------------------------
fuera_rango = ((df["satisfaccion"] < 1) | (df["satisfaccion"] > 5)).sum()
df.loc[(df["satisfaccion"] < 1) | (df["satisfaccion"] > 5), "satisfaccion"] = np.nan
mediana_satisfaccion = int(df["satisfaccion"].median())
df["satisfaccion"] = df["satisfaccion"].fillna(mediana_satisfaccion)
df["satisfaccion"] = df["satisfaccion"].astype(int)
reporte.append(("Satisfaccion fuera de rango -> imputada con mediana", fuera_rango))
print(f"\n[6] Satisfaccion fuera de [1-5]: {fuera_rango} -> imputada con mediana ({mediana_satisfaccion})")

# ---------------------------------------------------------------
# VERIFICACION FINAL
# ---------------------------------------------------------------
print("\n" + "=" * 60)
print("VERIFICACION FINAL")
print("=" * 60)
print(f"Filas finales          : {len(df)}")
print(f"Nulos restantes        :\n{df.isnull().sum()}")
print(f"Tiempos negativos      : {(df['tiempo_respuesta_hs'] < 0).sum()}")
print(f"Satisfaccion fuera 1-5 : {((df['satisfaccion'] < 1) | (df['satisfaccion'] > 5)).sum()}")
print(f"Sedes distintas        : {sorted(df['sede'].unique())}")

# ---------------------------------------------------------------
# RESUMEN DE CORRECCIONES
# ---------------------------------------------------------------
print("\n" + "=" * 60)
print("RESUMEN DE CORRECCIONES")
print("=" * 60)
for descripcion, cantidad in reporte:
    print(f"  {descripcion}: {cantidad}")

# Guardar dataset limpio
df.to_csv("tickets_limpios.csv", index=False)
print("\nArchivo guardado: tickets_limpios.csv")
