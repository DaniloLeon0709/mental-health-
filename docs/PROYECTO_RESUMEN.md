# 📊 Proyecto: Análisis de Salud Mental con Random Forest

## Resumen Ejecutivo

Este proyecto implementa un modelo de **Machine Learning** utilizando **Random Forest** para predecir problemas de salud mental basándose en factores sociodemográficos, laborales y de comportamiento.

---

## 🎯 Objetivos del Proyecto

1. **Preprocesar** el dataset de salud mental (292,364 registros)
2. **Entrenar** un modelo Random Forest optimizado
3. **Identificar** las variables más influyentes en problemas de salud mental
4. **Evaluar** el rendimiento del modelo con métricas apropiadas
5. **Visualizar** resultados de forma profesional

---

## 📁 Archivos del Proyecto

| Archivo | Descripción |
|---------|-------------|
| `Mental Health Dataset.csv` | Dataset original (292K+ registros) |
| `EDA_Preprocesamiento_MentalHealth.ipynb` | Notebook de exploración y preprocesamiento |
| `ml_random_forest.py` | **Script principal de ML con Random Forest** |
| `predict.py` | Script para hacer predicciones con modelo entrenado |
| `check_setup.py` | Verificación de configuración del proyecto |
| `requirements.txt` | Dependencias Python |
| `install.ps1` | Script de instalación automática (Windows) |
| `README.md` | Documentación completa |
| `USAGE.md` | Guía de uso con ejemplos |

---

## 🚀 Inicio Rápido

### Instalación (3 minutos)

```powershell
# Opción 1: Automática
.\install.ps1

# Opción 2: Manual
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Uso (2 pasos)

```powershell
# 1. Preprocesar datos (ejecutar notebook)
# → Genera: mental_health_scaled.csv

# 2. Entrenar modelo Random Forest
python ml_random_forest.py
# → Genera: modelo, métricas y visualizaciones
```

---

## 🔬 Metodología

### 1. Preprocesamiento

- ✅ Limpieza de datos (duplicados, valores faltantes)
- ✅ Codificación de variables categóricas (Label Encoding)
- ✅ Escalamiento de variables numéricas (StandardScaler)
- ✅ Generación de 3 datasets: limpio, codificado, escalado

### 2. Machine Learning

#### Modelo: Random Forest Classifier

**Características:**
- Algoritmo de ensamble robusto
- Manejo automático de interacciones entre variables
- Resistente a overfitting
- Proporciona importancia de features

#### Optimización de Hiperparámetros

**Método:** GridSearchCV con validación cruzada (5 folds)

**Hiperparámetros optimizados:**
- `n_estimators`: Número de árboles [100, 200, 300]
- `max_depth`: Profundidad máxima [10, 20, 30, None]
- `min_samples_split`: [2, 5, 10]
- `min_samples_leaf`: [1, 2, 4]
- `max_features`: ['sqrt', 'log2']
- `class_weight`: [None, 'balanced', 'balanced_subsample']

**Métrica de optimización:** F1-Score (weighted)

#### División de Datos

- **Entrenamiento:** 80% (estratificado)
- **Prueba:** 20% (estratificado)
- **Random state:** 42 (reproducibilidad)

### 3. Evaluación

**Métricas calculadas:**
- Accuracy
- Precision (weighted)
- Recall (weighted)
- F1-Score (weighted)
- ROC AUC
- Matriz de confusión
- Reporte de clasificación completo

### 4. Interpretabilidad

**Análisis de importancia de features (2 métodos):**

1. **Gini Importance**
   - Basado en reducción de impureza
   - Rápido de calcular
   - Integrado en Random Forest

2. **Permutation Importance**
   - Más robusto y confiable
   - Mide pérdida de rendimiento al permutar
   - Incluye intervalos de confianza

---

## 📊 Resultados Esperados

### Archivos Generados

```
models/
└── random_forest_model_latest.pkl    # Modelo entrenado

results/
└── results_latest.json                # Métricas y configuración

figures/
├── confusion_matrix.png               # Matriz de confusión
├── feature_importance_gini.png        # Top 15 features (Gini)
├── feature_importance_permutation.png # Top 15 features (Permutation)
└── roc_curve.png                      # Curva ROC
```

### Métricas Típicas

| Métrica | Rango Esperado |
|---------|----------------|
| Accuracy | 0.80 - 0.90 |
| Precision | 0.75 - 0.88 |
| Recall | 0.78 - 0.90 |
| F1-Score | 0.76 - 0.89 |
| ROC AUC | 0.85 - 0.95 |

### Variables Más Influyentes (Estimado)

1. Historia familiar de problemas mentales
2. Estrés creciente
3. Cambios en hábitos
4. Oscilaciones de humor
5. Dificultades de afrontamiento
6. Días en interiores
7. Debilidad social
8. Interés en el trabajo
9. Género
10. Ocupación

---

## 💡 Características Destacadas

### Buenas Prácticas Implementadas

✅ **Código Modular**
- Clase `MentalHealthRandomForest` con métodos especializados
- Pipeline completo en método `run_pipeline()`

✅ **Reproducibilidad**
- Random state fijo (42)
- Versionado de modelos con timestamp
- Guardado de hiperparámetros y configuración

✅ **Documentación**
- Docstrings en todas las funciones
- README completo con ejemplos
- USAGE.md con casos de uso

✅ **Validación Robusta**
- GridSearchCV con validación cruzada
- Estratificación en división de datos
- Múltiples métricas de evaluación

✅ **Visualizaciones Profesionales**
- Gráficos de alta calidad (300 DPI)
- Paletas de colores apropiadas
- Etiquetas descriptivas

✅ **Manejo de Errores**
- Try-catch en operaciones críticas
- Mensajes informativos de progreso
- Verificación de archivos requeridos

---

## 🔍 Casos de Uso

### 1. Investigación Académica
- Identificar factores de riesgo de salud mental
- Validar hipótesis sobre determinantes sociales
- Generar insights para políticas públicas

### 2. Predicción Clínica
- Screening de población en riesgo
- Priorización de recursos de salud mental
- Seguimiento de pacientes

### 3. Recursos Humanos
- Evaluación de bienestar laboral
- Diseño de programas de apoyo
- Prevención de burnout

### 4. Aprendizaje de ML
- Ejemplo completo de pipeline de ML
- Optimización de hiperparámetros
- Interpretabilidad de modelos

---

## 📈 Extensiones Futuras

### Mejoras del Modelo

1. **Algoritmos adicionales**
   - XGBoost, LightGBM
   - Redes neuronales
   - Ensemble de múltiples modelos

2. **Feature Engineering**
   - Interacciones entre variables
   - Polynomial features
   - Selección automática de features (RFE)

3. **Balanceo de clases**
   - SMOTE
   - ADASYN
   - Class weights personalizados

### Deployment

1. **API REST**
   - Flask/FastAPI
   - Endpoints para predicción
   - Swagger/OpenAPI documentation

2. **Containerización**
   - Docker
   - Docker Compose
   - CI/CD con GitHub Actions

3. **Cloud Deployment**
   - AWS SageMaker
   - Google Cloud AI Platform
   - Azure ML

### Monitoreo

1. **Model Drift Detection**
   - Monitoring de distribución de features
   - Alertas de degradación de rendimiento

2. **A/B Testing**
   - Comparación de versiones del modelo
   - Métricas de negocio

---

## 🛠️ Stack Tecnológico

| Componente | Tecnología |
|------------|------------|
| Lenguaje | Python 3.8+ |
| Manipulación de datos | pandas, numpy |
| Machine Learning | scikit-learn |
| Visualización | matplotlib, seaborn |
| Notebooks | Jupyter |
| Serialización | pickle, json |

---

## 📚 Referencias

- **Dataset**: Bhavik Jikadara, Kaggle - Mental Health Dataset
- **Random Forest**: Breiman, L. (2001). "Random Forests"
- **scikit-learn**: Pedregosa et al. (2011)

---

## 👥 Equipo

**Proyecto académico** - Análisis de Datos
- Universidad: [Tu Universidad]
- Semestre: Décimo Semestre
- Curso: Análisis de Datos

---

## 📝 Licencia

Proyecto académico para fines educativos.

---

## 📞 Soporte

Para problemas o preguntas:
1. Consulta `README.md` para documentación completa
2. Revisa `USAGE.md` para ejemplos de uso
3. Ejecuta `python check_setup.py` para diagnóstico
4. Contacta al equipo de desarrollo

---

**Última actualización:** Diciembre 2024  
**Versión:** 1.0

