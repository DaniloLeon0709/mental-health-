# Guía de Uso Rápido - Proyecto Random Forest

## 🚀 Inicio Rápido (5 pasos)

### 1️⃣ Instalar dependencias

```powershell
# Opción A: Usar script de instalación automática
.\install.ps1

# Opción B: Manual
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2️⃣ Preprocesar datos

Abre y ejecuta el notebook `EDA_Preprocesamiento_MentalHealth.ipynb`

Esto generará 3 archivos CSV:
- ✅ `mental_health_procesado.csv`
- ✅ `mental_health_encoded.csv`
- ✅ `mental_health_scaled.csv`

### 3️⃣ Entrenar modelo Random Forest

```powershell
python ml_random_forest.py
```

El script automáticamente:
- Carga datos preprocesados
- Optimiza hiperparámetros
- Entrena el modelo
- Genera visualizaciones
- Guarda modelo y resultados

**⏱ Tiempo estimado**: 10-30 minutos (depende de tu hardware)

### 4️⃣ Revisar resultados

Archivos generados:

```
models/
  └── random_forest_model_latest.pkl  ← Modelo entrenado

results/
  └── results_latest.json  ← Métricas y configuración

figures/
  ├── confusion_matrix.png
  ├── feature_importance_gini.png
  ├── feature_importance_permutation.png
  └── roc_curve.png
```

### 5️⃣ Hacer predicciones (opcional)

```powershell
python predict.py mental_health_scaled.csv
```

---

## 📊 Ejemplos de Código

### Cargar y usar el modelo entrenado

```python
import pickle
import pandas as pd

# Cargar modelo
with open('models/random_forest_model_latest.pkl', 'rb') as f:
    model = pickle.load(f)

# Cargar datos nuevos (deben estar preprocesados)
X_new = pd.read_csv('datos_nuevos_preprocesados.csv')

# Predecir
predictions = model.predict(X_new)
probabilities = model.predict_proba(X_new)

print(f"Predicciones: {predictions}")
print(f"Probabilidades: {probabilities}")
```

### Personalizar entrenamiento

```python
from ml_random_forest import MentalHealthRandomForest

# Crear pipeline personalizado
ml = MentalHealthRandomForest(random_state=42)

# Cargar datos con variable objetivo específica
ml.load_data(
    filepath='mental_health_encoded.csv',
    target_col='treatment_encoded'  # Cambiar variable objetivo
)

# Dividir datos con proporción personalizada
ml.split_data(test_size=0.3)  # 30% para prueba

# Entrenar baseline
ml.train_baseline()

# Optimizar con validación cruzada personalizada
ml.optimize_hyperparameters(cv=10)  # 10 folds

# Evaluar y guardar
ml.evaluate_model()
ml.feature_importance_analysis()
ml.plot_results()
ml.save_model()
```

### Análisis de importancia de features

```python
import json

# Cargar resultados
with open('results/results_latest.json', 'r', encoding='utf-8') as f:
    results = json.load(f)

# Top 10 features más importantes (Gini)
gini_features = results['feature_importance_gini']['features'][:10]
gini_scores = results['feature_importance_gini']['importances'][:10]

print("Top 10 Features (Gini):")
for feat, score in zip(gini_features, gini_scores):
    print(f"  {feat.replace('_encoded', '')}: {score:.4f}")

# Top 10 features (Permutation)
perm_features = results['feature_importance_permutation']['features'][:10]
perm_means = results['feature_importance_permutation']['importances_mean'][:10]
perm_stds = results['feature_importance_permutation']['importances_std'][:10]

print("\nTop 10 Features (Permutation):")
for feat, mean, std in zip(perm_features, perm_means, perm_stds):
    print(f"  {feat.replace('_encoded', '')}: {mean:.4f} ± {std:.4f}")
```

### Evaluar con nuevos datos

```python
import pickle
import pandas as pd
from sklearn.metrics import classification_report, accuracy_score

# Cargar modelo
with open('models/random_forest_model_latest.pkl', 'rb') as f:
    model = pickle.load(f)

# Cargar datos de validación
df_val = pd.read_csv('datos_validacion_preprocesados.csv')

# Separar features y target
feature_cols = [col for col in df_val.columns if col.endswith('_encoded')]
feature_cols.remove('Mental_Health_History_encoded')  # Quitar target

X_val = df_val[feature_cols]
y_val = df_val['Mental_Health_History_encoded']

# Predecir
y_pred = model.predict(X_val)

# Evaluar
accuracy = accuracy_score(y_val, y_pred)
report = classification_report(y_val, y_pred)

print(f"Accuracy en validación: {accuracy:.4f}")
print(f"\n{report}")
```

---

## 🔧 Solución de Problemas

### Error: "No module named 'pandas'"

**Solución:**
```powershell
# Asegúrate de tener el entorno virtual activado
.\.venv\Scripts\Activate.ps1

# Reinstala dependencias
pip install -r requirements.txt
```

### Error: "No se encontró archivo de datos preprocesados"

**Solución:**
1. Ejecuta primero el notebook `EDA_Preprocesamiento_MentalHealth.ipynb`
2. Verifica que se generaron los archivos CSV

### Error: "Memory Error" durante entrenamiento

**Solución:**
```python
# Reduce el tamaño del grid de búsqueda
# En ml_random_forest.py, modifica optimize_hyperparameters():

param_grid = {
    'n_estimators': [100, 200],  # Reduce opciones
    'max_depth': [10, 20],       # Reduce opciones
    'min_samples_split': [2, 5],
    'min_samples_leaf': [1, 2],
    'max_features': ['sqrt'],
    'class_weight': ['balanced']
}
```

### Entrenamiento muy lento

**Solución:**
```python
# Reduce el número de folds en validación cruzada
ml.optimize_hyperparameters(cv=3)  # En vez de 5

# O usa un subset de datos para pruebas rápidas
from sklearn.model_selection import train_test_split
X_sample, _, y_sample, _ = train_test_split(
    ml.X_train, ml.y_train, 
    train_size=0.1,  # Solo 10% de datos
    random_state=42
)
```

---

## 📈 Interpretación de Resultados

### Métricas del Modelo

```json
{
  "accuracy": 0.8523,     // 85.23% de predicciones correctas
  "precision": 0.8456,    // Precisión promedio por clase
  "recall": 0.8512,       // Sensibilidad promedio
  "f1_score": 0.8483,     // Balance entre precision y recall
  "roc_auc": 0.9234       // Capacidad de discriminación
}
```

**Interpretación:**
- **Accuracy > 0.80**: Modelo bueno
- **F1-Score > 0.75**: Balance aceptable
- **ROC AUC > 0.90**: Excelente capacidad discriminativa

### Importancia de Features

**Gini Importance**: Mide reducción de impureza
- ✅ Rápido de calcular
- ⚠️ Puede estar sesgado hacia features categóricas con muchos valores

**Permutation Importance**: Mide pérdida de rendimiento al permutar
- ✅ Más robusto y confiable
- ✅ Incluye intervalos de confianza
- ⚠️ Más lento de calcular

**Recomendación**: Usar ambos métodos y considerar features que aparecen en ambos top 10.

---

## 💡 Tips y Mejores Prácticas

### 1. Reproducibilidad

Siempre usa el mismo `random_state` para resultados reproducibles:
```python
ml = MentalHealthRandomForest(random_state=42)
```

### 2. Validación

Nunca evalúes el modelo con los datos de entrenamiento:
```python
# ❌ MAL
y_pred = model.predict(X_train)
accuracy_score(y_train, y_pred)  # Muy optimista

# ✅ BIEN
y_pred = model.predict(X_test)
accuracy_score(y_test, y_pred)  # Real
```

### 3. Balanceo de clases

Si tienes clases desbalanceadas, usa `class_weight='balanced'`:
```python
RandomForestClassifier(class_weight='balanced')
```

### 4. Interpretabilidad

Para explicar predicciones individuales, considera usar SHAP:
```python
# pip install shap
import shap

explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X_test)
shap.summary_plot(shap_values, X_test)
```

### 5. Monitoreo del modelo

Guarda métricas con timestamp para comparar versiones:
```python
# Los archivos se guardan automáticamente con timestamp
# models/random_forest_model_20241204_153022.pkl
# results/results_20241204_153022.json
```

---

## 🎯 Próximos Pasos

1. **Experimentar con otros algoritmos**
   - XGBoost
   - LightGBM
   - Redes Neuronales

2. **Feature Engineering**
   - Crear nuevas features combinando existentes
   - Selección de features con RFE

3. **Validación externa**
   - Conseguir dataset de validación independiente
   - Evaluar generalización del modelo

4. **Deployment**
   - Crear API con Flask/FastAPI
   - Dockerizar la aplicación
   - Deploy en cloud (AWS, GCP, Azure)

---

## 📚 Recursos Adicionales

- [Documentación scikit-learn](https://scikit-learn.org/)
- [Random Forest explicado](https://www.youtube.com/watch?v=J4Wdy0Wc_xQ)
- [Interpretación de modelos](https://christophm.github.io/interpretable-ml-book/)
- [SHAP para Random Forest](https://shap.readthedocs.io/)

---

**¿Preguntas?** Revisa el README.md o consulta la documentación del código.

