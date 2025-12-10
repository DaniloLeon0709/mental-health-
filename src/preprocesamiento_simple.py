"""
Script de Preprocesamiento de Datos - Mental Health
VersiÃ³n simplificada sin visualizaciones (solo procesamiento)
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from pathlib import Path
import warnings
warnings.filterwarnings("ignore")

print("="*70)
print("PREPROCESAMIENTO DE DATOS - MENTAL HEALTH")
print("="*70)

# ConfiguraciÃ³n de rutas
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'

# 1. CARGAR DATOS
print("\n1. Cargando dataset...")
data_path = DATA_DIR / "Mental Health Dataset.csv"

if not data_path.exists():
    raise FileNotFoundError(f"No se encontrÃ³: {data_path}")

df = pd.read_csv(data_path, low_memory=False)
print(f"   âœ“ Cargado: {len(df):,} filas x {df.shape[1]} columnas")

# 2. LIMPIAR DATOS
print("\n2. Limpiando datos...")

# Valores faltantes
missing_before = df.isnull().sum().sum()
print(f"   - Valores faltantes antes: {missing_before:,}")

# Imputar valores faltantes en 'self_employed' con la moda
if 'self_employed' in df.columns and df['self_employed'].isnull().any():
    mode_value = df['self_employed'].mode()[0]
    df['self_employed'].fillna(mode_value, inplace=True)
    print(f"   - self_employed imputado con: '{mode_value}'")

missing_after = df.isnull().sum().sum()
print(f"   - Valores faltantes despuÃ©s: {missing_after:,}")

# Duplicados
dup_before = df.duplicated().sum()
print(f"   - Duplicados antes: {dup_before:,}")

df_clean = df.drop_duplicates().reset_index(drop=True)

dup_after = df_clean.duplicated().sum()
print(f"   - Duplicados despuÃ©s: {dup_after:,}")
print(f"   âœ“ Dataset limpio: {len(df_clean):,} filas")

# 3. CODIFICAR VARIABLES CATEGÃ“RICAS
print("\n3. Codificando variables categÃ³ricas...")

df_encoded = df_clean.copy()

# Excluir Timestamp
categorical_cols = df_encoded.select_dtypes(include=['object']).columns.tolist()
if 'Timestamp' in categorical_cols:
    categorical_cols.remove('Timestamp')
    df_encoded = df_encoded.drop('Timestamp', axis=1)

label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df_encoded[col + '_encoded'] = le.fit_transform(df_encoded[col].astype(str))
    label_encoders[col] = le

print(f"   âœ“ {len(categorical_cols)} variables codificadas")

# 4. ESCALAR VARIABLES NUMÃ‰RICAS
print("\n4. Escalando variables numÃ©ricas...")

df_scaled = df_encoded.copy()

# Seleccionar solo columnas numÃ©ricas (encoded)
numeric_cols = df_scaled.select_dtypes(include=[np.number]).columns.tolist()

# IMPORTANTE: Excluir variables objetivo del escalamiento
target_cols = [
    'Mental_Health_History_encoded',
    'treatment_encoded',
    'Mood_Swings_encoded'
]

# Filtrar columnas a escalar (excluir targets)
cols_to_scale = [col for col in numeric_cols if col not in target_cols]

if len(cols_to_scale) > 0:
    scaler = StandardScaler()
    df_scaled[cols_to_scale] = scaler.fit_transform(df_scaled[cols_to_scale])
    print(f"   âœ“ {len(cols_to_scale)} variables escaladas")
    print(f"   âœ“ {len([c for c in target_cols if c in numeric_cols])} variables objetivo NO escaladas (mantienen valores discretos)")

# 5. EXPORTAR DATASETS
print("\n5. Exportando datasets procesados...")

# Guardar datasets
processed_path = DATA_DIR / "mental_health_procesado.csv"
encoded_path = DATA_DIR / "mental_health_encoded.csv"
scaled_path = DATA_DIR / "mental_health_scaled.csv"

df_clean.to_csv(processed_path, index=False)
print(f"   âœ“ {processed_path.name}")
print(f"     TamaÃ±o: {len(df_clean):,} filas x {df_clean.shape[1]} columnas")

df_encoded.to_csv(encoded_path, index=False)
print(f"   âœ“ {encoded_path.name}")
print(f"     TamaÃ±o: {len(df_encoded):,} filas x {df_encoded.shape[1]} columnas")

df_scaled.to_csv(scaled_path, index=False)
print(f"   âœ“ {scaled_path.name}")
print(f"     TamaÃ±o: {len(df_scaled):,} filas x {df_scaled.shape[1]} columnas")

# RESUMEN
print("\n" + "="*70)
print("âœ“ PREPROCESAMIENTO COMPLETADO")
print("="*70)
print(f"\nArchivos generados en: {DATA_DIR}")
print(f"\n1. mental_health_procesado.csv  - Datos limpios")
print(f"2. mental_health_encoded.csv    - Variables codificadas")
print(f"3. mental_health_scaled.csv     - Variables escaladas")
print(f"\nPrÃ³ximo paso: python src/ml_random_forest.py")
print("="*70)


