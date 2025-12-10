# 🧠 Proyecto de Análisis de Salud Mental con Random Forest e Interfaz Web

## 📋 Descripción

Proyecto completo de **Machine Learning** con **interfaz web interactiva** para predecir problemas de salud mental utilizando **Random Forest**. Incluye análisis exploratorio, preprocesamiento de datos, entrenamiento de modelo y una aplicación web desarrollada con **Streamlit** para visualización interactiva.

---

## 🎯 Características Principales

### 🤖 Machine Learning
- Modelo Random Forest optimizado con GridSearchCV
- Análisis de importancia de features (Gini + Permutation)
- Evaluación completa con múltiples métricas
- Predicciones con intervalos de confianza

### 🌐 Interfaz Web Interactiva
- **Exploración de datos** con gráficos interactivos
- **Análisis de variables** vs variable objetivo
- **Visualización de métricas** del modelo
- **Predicciones en tiempo real**
- **Análisis de importancia** de variables
- Gráficos con Plotly (interactivos y responsivos)

---

## 📁 Estructura del Proyecto

```
mental_health/
│
├── data/                              # Datos
│   ├── Mental Health Dataset.csv     # Dataset original
│   ├── mental_health_procesado.csv   # Datos limpios
│   ├── mental_health_encoded.csv     # Datos codificados
│   └── mental_health_scaled.csv      # Datos escalados
│
├── notebooks/                         # Jupyter Notebooks
│   └── EDA_Preprocesamiento_MentalHealth.ipynb
│
├── src/                               # Código fuente
│   ├── ml_random_forest.py           # Script principal de ML
│   └── predict.py                    # Script de predicciones
│
├── app/                               # Aplicación Web
│   └── app.py                        # Aplicación Streamlit
│
├── scripts/                           # Scripts auxiliares
│   ├── check_setup.py                # Verificación del proyecto
│   └── install.ps1                   # Instalación automática
│
├── docs/                              # Documentación
│   ├── README.md                     # Este archivo
│   ├── USAGE.md                      # Guía de uso
│   └── PROYECTO_RESUMEN.md           # Resumen ejecutivo
│
├── models/                            # Modelos entrenados (generado)
│   └── random_forest_model_latest.pkl
│
├── results/                           # Resultados (generado)
│   └── results_latest.json
│
├── figures/                           # Visualizaciones (generado)
│   ├── confusion_matrix.png
│   ├── feature_importance_gini.png
│   ├── feature_importance_permutation.png
│   └── roc_curve.png
│
├── tests/                             # Tests (futuro)
│
├── requirements.txt                   # Dependencias
└── README.md                         # Este archivo
```

---

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Paso 1: Instalar Dependencias

**Opción A: Automática (Windows)**
```powershell
.\scripts\install.ps1
```

**Opción B: Manual**
```bash
# Crear entorno virtual (recomendado)
python -m venv .venv

# Activar entorno virtual
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Linux/Mac:
source .venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### Paso 2: Verificar Instalación

```bash
python scripts/check_setup.py
```

---

## 📊 Uso del Proyecto

### 1️⃣ Preprocesamiento de Datos

Tienes 2 opciones para preprocesar los datos:

**Opción A: Script Python** ⚡ (Recomendado - Más rápido y automatizado)

```bash
python src/preprocesamiento.py
```

**Opción B: Jupyter Notebook** 📓 (Interactivo con visualizaciones)

```bash
jupyter notebook notebooks/EDA_Preprocesamiento_MentalHealth.ipynb
```

Ambas opciones generan los mismos 3 archivos CSV preprocesados en `data/`:
- ✅ `mental_health_procesado.csv` - Datos limpios (sin nulos ni duplicados)
- ✅ `mental_health_encoded.csv` - Variables categóricas codificadas con Label Encoding
- ✅ `mental_health_scaled.csv` - Variables numéricas escaladas con StandardScaler

### 2️⃣ Entrenar Modelo Random Forest

```bash
python src/ml_random_forest.py
```

Esto:
- Carga datos preprocesados
- Optimiza hiperparámetros (GridSearchCV)
- Evalúa el modelo
- Genera visualizaciones
- Guarda modelo y resultados

⏱ **Tiempo estimado**: 10-30 minutos

### 3️⃣ Ejecutar Interfaz Web Interactiva ⭐

```bash
streamlit run app/app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

### 4️⃣ Hacer Predicciones (Opcional)

```bash
python src/predict.py data/mental_health_scaled.csv
```

---

## 🌐 Interfaz Web - Funcionalidades

### 🏠 Inicio
- Resumen del proyecto
- Estadísticas rápidas del dataset
- Guía de navegación

### 📊 Exploración de Datos
- **Vista General**: Primeras filas y metadata
- **Distribuciones**: Gráficos interactivos de variables
- **Correlaciones**: Matriz de correlación con heatmap
- **Estadísticas**: Descriptivos completos

### 📈 Análisis de Variables
- **Selección interactiva** de variables
- **Gráficos agrupados** por variable objetivo
- **Tablas de contingencia** y porcentajes
- **Test Chi-cuadrado** para significancia estadística
- **Mapas de calor** de frecuencias

### 🤖 Modelo ML
- **Métricas de rendimiento**: Accuracy, Precision, Recall, F1, ROC AUC
- **Configuración del modelo**: Hiperparámetros óptimos
- **Visualizaciones**: Matriz de confusión, ROC curve

### 🎯 Predicciones
- **Formulario interactivo** para predicciones individuales
- **Carga de archivos CSV** para predicciones masivas
- **Probabilidades por clase**

### 📉 Importancia de Features
- **Gráficos interactivos** de importancia (Gini y Permutation)
- **Tablas comparativas**
- **Análisis de consistencia** entre métodos

---

## 📈 Resultados Esperados

### Métricas del Modelo

| Métrica | Rango Esperado |
|---------|----------------|
| Accuracy | 0.80 - 0.90 |
| Precision | 0.75 - 0.88 |
| Recall | 0.78 - 0.90 |
| F1-Score | 0.76 - 0.89 |
| ROC AUC | 0.85 - 0.95 |

### Variables Más Influyentes

1. Historia familiar de problemas mentales
2. Estrés creciente
3. Cambios en hábitos
4. Oscilaciones de humor
5. Dificultades de afrontamiento
6. Días en interiores
7. Debilidad social
8. Interés en el trabajo

---

## 🛠️ Stack Tecnológico

| Componente | Tecnología | Versión |
|------------|------------|---------|
| Lenguaje | Python | 3.8+ |
| ML Framework | scikit-learn | 1.0+ |
| Interfaz Web | Streamlit | 1.28+ |
| Visualización | Plotly, Matplotlib, Seaborn | Latest |
| Data Processing | pandas, numpy | Latest |
| Notebooks | Jupyter | Latest |

---

## 💡 Comandos Rápidos

```bash
# Verificar configuración
python scripts/check_setup.py

# Entrenar modelo
python src/ml_random_forest.py

# Ejecutar app web 🌟
streamlit run app/app.py

# Hacer predicciones
python src/predict.py data/mental_health_scaled.csv

# Ejecutar notebook
jupyter notebook notebooks/EDA_Preprocesamiento_MentalHealth.ipynb
```

---

## 🔧 Solución de Problemas

### Error: "No module named 'streamlit'"

```bash
pip install streamlit plotly streamlit-option-menu
```

### Error: "Modelo no encontrado"

1. Ejecuta el notebook de preprocesamiento
2. Ejecuta: `python src/ml_random_forest.py`

### La app web no se abre automáticamente

Abre manualmente en tu navegador: `http://localhost:8501`

### Puerto 8501 ya en uso

```bash
streamlit run app/app.py --server.port 8502
```

---

## 📚 Documentación Adicional

- **`docs/USAGE.md`**: Guía detallada de uso con ejemplos
- **`docs/PROYECTO_RESUMEN.md`**: Resumen ejecutivo y metodología
- **Código fuente**: Todos los scripts tienen docstrings completos

---

## 🎓 Características para Presentación

✅ **Interfaz web profesional** con Streamlit
✅ **Gráficos interactivos** con Plotly
✅ **Análisis estadístico** completo
✅ **Modelo ML optimizado** con GridSearchCV
✅ **Código modular** y documentado
✅ **Visualizaciones profesionales** (300 DPI)
✅ **Reproducibilidad** garantizada
✅ **Buenas prácticas** de ML

---

## 👥 Autores

**Proyecto académico** - Análisis de Datos  
Universidad - Décimo Semestre

---

## 📝 Licencia

Proyecto académico para fines educativos.

---

## 🌟 Demo de la Aplicación Web

Para ver la aplicación en acción:

```bash
streamlit run app/app.py
```

Luego navega por:
1. 📊 **Exploración de Datos** - Visualiza distribuciones interactivas
2. 📈 **Análisis de Variables** - Descubre cómo influyen en salud mental
3. 🤖 **Modelo ML** - Revisa métricas y visualizaciones
4. 🎯 **Predicciones** - Haz predicciones individuales
5. 📉 **Importancia** - Identifica variables clave

---

**🚀 ¡Comienza ahora!**

```bash
# 1. Instalar
pip install -r requirements.txt

# 2. Verificar
python scripts/check_setup.py

# 3. Ejecutar App Web
streamlit run app/app.py
```

---

**Última actualización**: Diciembre 2024  
**Versión**: 2.0 (con interfaz web)

