"""
Script Simplificado de Machine Learning - Random Forest
Sin GridSearchCV para evitar problemas de memoria
"""

import pandas as pd
import numpy as np
import pickle
import json
from pathlib import Path
from datetime import datetime

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

print("="*70)
print("ENTRENAMIENTO RANDOM FOREST - VERSION SIMPLIFICADA")
print("="*70)

# Configuración de rutas
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'
MODELS_DIR = BASE_DIR / 'models'
RESULTS_DIR = BASE_DIR / 'results'
FIGURES_DIR = BASE_DIR / 'figures'

# Crear directorios
for dir_path in [MODELS_DIR, RESULTS_DIR, FIGURES_DIR]:
    dir_path.mkdir(exist_ok=True)

# 1. CARGAR DATOS
print("\n1. Cargando datos...")
data_path = DATA_DIR / 'mental_health_scaled.csv'
df = pd.read_csv(data_path)
print(f"   OK Datos cargados: {len(df):,} filas x {df.shape[1]} columnas")

# 2. PREPARAR FEATURES Y TARGET
print("\n2. Preparando features y target...")
target_col = 'Mental_Health_History_encoded'
feature_cols = [col for col in df.columns if col.endswith('_encoded') and col != target_col]

X = df[feature_cols]
y = df[target_col]

print(f"   OK Features: {len(feature_cols)}")
print(f"   OK Target: {target_col}")
print(f"\n   Distribucion del target:")
print(y.value_counts())

# 3. DIVIDIR DATOS
print("\n3. Dividiendo datos...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"   OK Entrenamiento: {len(X_train):,} muestras")
print(f"   OK Prueba: {len(X_test):,} muestras")

# 4. ENTRENAR MODELO RANDOM FOREST
print("\n4. Entrenando Random Forest...")
print("   Configuracion: n_estimators=200, max_depth=20, random_state=42")

rf_model = RandomForestClassifier(
    n_estimators=200,
    max_depth=20,
    min_samples_split=5,
    min_samples_leaf=2,
    max_features='sqrt',
    random_state=42,
    n_jobs=1,  # Sin paralelización para evitar errores
    verbose=1
)

rf_model.fit(X_train, y_train)
print("   OK Modelo entrenado!")

# 5. EVALUAR MODELO
print("\n5. Evaluando modelo...")
y_pred = rf_model.predict(X_test)

# Calcular métricas
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)

print(f"\n   RESULTADOS:")
print(f"   Accuracy:  {accuracy:.4f} ({accuracy*100:.2f}%)")
print(f"   Precision: {precision:.4f}")
print(f"   Recall:    {recall:.4f}")
print(f"   F1-Score:  {f1:.4f}")

# Reporte detallado
print("\n   Reporte de clasificacion:")
print(classification_report(y_test, y_pred, zero_division=0))

# 6. IMPORTANCIA DE FEATURES
print("\n6. Analizando importancia de features...")
importances = rf_model.feature_importances_
indices = np.argsort(importances)[::-1]

print("\n   Top 10 features mas importantes:")
for i in range(min(10, len(feature_cols))):
    idx = indices[i]
    feat_name = feature_cols[idx].replace('_encoded', '')
    print(f"   {i+1:2d}. {feat_name:40s} {importances[idx]:.4f}")

# 7. VISUALIZACIONES
print("\n7. Generando visualizaciones...")

# Matriz de confusión
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=True)
plt.title('Matriz de Confusion - Random Forest', fontsize=14, fontweight='bold')
plt.ylabel('Clase Real')
plt.xlabel('Clase Predicha')
plt.tight_layout()
plt.savefig(FIGURES_DIR / 'confusion_matrix.png', dpi=300, bbox_inches='tight')
plt.close()
print("   OK confusion_matrix.png")

# Importancia de features
plt.figure(figsize=(12, 8))
top_n = 15
features_clean = [feature_cols[i].replace('_encoded', '') for i in indices[:top_n]]
colors = plt.cm.viridis(np.linspace(0, 1, top_n))
plt.barh(range(top_n), importances[indices[:top_n]], color=colors)
plt.yticks(range(top_n), features_clean)
plt.xlabel('Importancia', fontweight='bold')
plt.title(f'Top {top_n} Features Mas Importantes - Random Forest', fontsize=14, fontweight='bold')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(FIGURES_DIR / 'feature_importance.png', dpi=300, bbox_inches='tight')
plt.close()
print("   OK feature_importance.png")

# 8. GUARDAR MODELO Y RESULTADOS
print("\n8. Guardando modelo y resultados...")

# Guardar modelo
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
model_path = MODELS_DIR / f'random_forest_model_{timestamp}.pkl'
with open(model_path, 'wb') as f:
    pickle.dump(rf_model, f)
print(f"   OK {model_path.name}")

# Guardar como latest
latest_path = MODELS_DIR / 'random_forest_model_latest.pkl'
with open(latest_path, 'wb') as f:
    pickle.dump(rf_model, f)
print(f"   OK random_forest_model_latest.pkl")

# Guardar resultados
results = {
    'timestamp': timestamp,
    'accuracy': float(accuracy),
    'precision': float(precision),
    'recall': float(recall),
    'f1_score': float(f1),
    'n_samples_train': len(X_train),
    'n_samples_test': len(X_test),
    'n_features': len(feature_cols),
    'target_name': target_col,
    'feature_names': feature_cols,
    'feature_importance': {
        'features': [feature_cols[i] for i in indices],
        'importances': importances[indices].tolist()
    },
    'confusion_matrix': cm.tolist(),
    'classification_report': classification_report(y_test, y_pred, output_dict=True, zero_division=0),
    'model_params': {
        'n_estimators': 200,
        'max_depth': 20,
        'min_samples_split': 5,
        'min_samples_leaf': 2,
        'max_features': 'sqrt',
        'random_state': 42
    }
}

results_path = RESULTS_DIR / f'results_{timestamp}.json'
with open(results_path, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
print(f"   OK {results_path.name}")

# Guardar como latest
latest_results_path = RESULTS_DIR / 'results_latest.json'
with open(latest_results_path, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
print(f"   OK results_latest.json")

# RESUMEN FINAL
print("\n" + "="*70)
print("OK ENTRENAMIENTO COMPLETADO")
print("="*70)
print(f"\nModelo Random Forest entrenado exitosamente!")
print(f"\nMETRICAS FINALES:")
print(f"  Accuracy:  {accuracy:.4f} ({accuracy*100:.2f}%)")
print(f"  Precision: {precision:.4f}")
print(f"  Recall:    {recall:.4f}")
print(f"  F1-Score:  {f1:.4f}")
print(f"\nARCHIVOS GENERADOS:")
print(f"  Modelo:     {MODELS_DIR}/")
print(f"  Resultados: {RESULTS_DIR}/")
print(f"  Figuras:    {FIGURES_DIR}/")
print(f"\nProximo paso: streamlit run app/app.py")
print("="*70)

