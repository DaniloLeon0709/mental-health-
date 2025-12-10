# Mental Health Analysis - Proyecto Random Forest

## Descripción

Sistema de predicción de problemas de salud mental utilizando algoritmos de Machine Learning (Random Forest). El modelo alcanza una precisión del 98.05% analizando 15 variables relacionadas con el bienestar mental, factores laborales y sociales.

## Instalación

### Requisitos previos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Instalar dependencias

```bash
pip install -r requirements.txt
```

Las principales librerías incluidas son:
- pandas: Manipulación de datos
- numpy: Operaciones numéricas
- scikit-learn: Algoritmos de Machine Learning
- matplotlib, seaborn: Visualización de datos
- streamlit: Interfaz web interactiva

## Uso del Proyecto

### 1. Verificar instalación

```bash
python scripts/check_setup.py
```

Este script verifica que todas las dependencias estén instaladas y los archivos necesarios estén presentes.

### 2. Preprocesamiento de datos

Existen dos opciones para preprocesar los datos:

**Opción A: Script Python (Recomendado)**
```bash
python src/preprocesamiento_simple.py
```
Tiempo estimado: 2-5 minutos

**Opción B: Jupyter Notebook (Interactivo)**
```bash
jupyter notebook notebooks/EDA_Preprocesamiento_MentalHealth.ipynb
```
Ejecutar todas las celdas. Tiempo estimado: 5-10 minutos

Ambas opciones generan tres archivos CSV en la carpeta `data/`:
- mental_health_procesado.csv: Datos limpios sin valores faltantes ni duplicados
- mental_health_encoded.csv: Variables categóricas codificadas numéricamente
- mental_health_scaled.csv: Variables numéricas normalizadas

### 3. Entrenar modelo (Opcional)

Si deseas re-entrenar el modelo con nuevos datos:

```bash
python src/ml_random_forest_simple.py
```

Tiempo estimado: 15-30 segundos

Este paso genera:
- Modelo entrenado en `models/random_forest_model_latest.pkl`
- Métricas y resultados en `results/results_latest.json`
- Visualizaciones en `figures/`

### 4. Ejecutar aplicaciones

**Aplicación web Streamlit:**
```bash
streamlit run app/app.py
```
La aplicación se abrirá automáticamente en http://localhost:8501

**Interfaz web Bootstrap (alternativa):**
Abrir directamente el archivo `frontend/index.html` en el navegador o usar un servidor local:
```bash
cd frontend
python -m http.server 8000
```
Luego abrir http://localhost:8000

## Estructura del Proyecto

```
mental_health/
│
├── data/                           # Datasets
│   ├── Mental Health Dataset.csv  # Dataset original (292,364 registros)
│   ├── mental_health_procesado.csv
│   ├── mental_health_encoded.csv
│   └── mental_health_scaled.csv
│
├── src/                            # Scripts de procesamiento y ML
│   ├── preprocesamiento_simple.py # Limpieza y transformación de datos
│   ├── ml_random_forest_simple.py # Entrenamiento del modelo
│   └── predict.py                 # Predicciones con modelo entrenado
│
├── models/                         # Modelos entrenados
│   └── random_forest_model_latest.pkl
│
├── results/                        # Resultados y métricas
│   └── results_latest.json
│
├── figures/                        # Gráficos generados
│   ├── confusion_matrix.png
│   └── feature_importance.png
│
├── frontend/                       # Interfaz web Bootstrap
│   ├── index.html
│   ├── css/styles.css
│   └── js/
│       ├── data.js
│       ├── charts.js
│       ├── predictor.js
│       └── main.js
│
├── app/                            # Aplicación Streamlit
│   └── app.py
│
├── scripts/                        # Scripts auxiliares
│   └── check_setup.py
│
└── docs/                           # Documentación adicional
    └── README.md
```

## Descripción de Archivos Principales

### Datos
- **Mental Health Dataset.csv**: Dataset original con 292,364 registros y 17 variables sobre salud mental, factores laborales y personales.

### Scripts de procesamiento
- **preprocesamiento_simple.py**: Realiza limpieza de datos (eliminación de valores nulos y duplicados), codificación de variables categóricas usando LabelEncoder, y escalamiento de variables numéricas con StandardScaler.

- **ml_random_forest_simple.py**: Entrena un modelo Random Forest con 200 árboles de decisión. Incluye división de datos (80/20), entrenamiento, evaluación de métricas (accuracy, precision, recall, F1-score), análisis de importancia de variables y generación de visualizaciones.

- **predict.py**: Permite hacer predicciones individuales utilizando el modelo entrenado.

### Aplicaciones
- **app/app.py**: Aplicación web interactiva con Streamlit que permite visualizar datos, explorar el modelo y hacer predicciones.

- **frontend/index.html**: Interfaz web alternativa desarrollada con Bootstrap 5 y JavaScript ES6. Incluye navegación SPA, formulario de predicción interactivo, gráficos con Chart.js y sistema de recomendaciones.

### Scripts de JavaScript (frontend)
- **data.js**: Contiene los datos del modelo (métricas, importancia de variables, matriz de confusión) y funciones auxiliares para predicción simulada.

- **charts.js**: Configuración y generación de todos los gráficos usando Chart.js (importancia de variables, matriz de confusión, distribución de clases, etc.).

- **predictor.js**: Maneja el formulario de predicción, procesa las respuestas del usuario, muestra resultados y genera recomendaciones personalizadas.

- **main.js**: Lógica principal de la aplicación, navegación entre secciones, animaciones y funcionalidades auxiliares.

### Utilidades
- **check_setup.py**: Verifica la instalación de dependencias, existencia de archivos de datos, modelos entrenados y visualizaciones.

## Resultados del Modelo

El modelo Random Forest entrenado alcanza las siguientes métricas:

- Accuracy: 98.05%
- Precision: 98.05%
- Recall: 98.05%
- F1-Score: 98.05%

### Variables más importantes

Las 5 variables con mayor influencia en la predicción:

1. Ocupación (18.37%)
2. Días en interiores (17.88%)
3. Debilidad social (11.70%)
4. Estrés creciente (11.52%)
5. Interés en trabajo (10.23%)

### Clases predichas

El modelo clasifica en tres categorías:
- No: Sin problemas de salud mental
- Yes: Con problemas de salud mental
- Maybe: Posibles problemas de salud mental

## Documentación Adicional

Para información más detallada sobre:
- Metodología del proyecto: Ver `docs/PROYECTO_RESUMEN.md`
- Guía de uso completa: Ver `docs/README.md`
- Ejemplos de predicción: Ver `docs/USAGE.md`

## Notas Técnicas

- Dataset balanceado: Yes (35.6%), No (32.6%), Maybe (31.8%)
- Tiempo de entrenamiento: Aproximadamente 16 segundos
- Número de árboles: 200
- Profundidad máxima: 20
- Datos de entrenamiento: 232,040 muestras
- Datos de prueba: 58,011 muestras

## Autor

Proyecto desarrollado para el curso de Análisis de Datos - Décimo Semestre
Universidad - Diciembre 2024

