"""
Aplicación Web Interactiva - Análisis de Salud Mental
Proyecto: Random Forest para Predicción de Problemas de Salud Mental

Esta aplicación permite:
- Explorar el dataset interactivamente
- Visualizar la influencia de variables en el target
- Entrenar y evaluar el modelo Random Forest
- Hacer predicciones individuales
- Analizar importancia de features
"""

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import json
from pathlib import Path
import sys

# Agregar path del proyecto
sys.path.append(str(Path(__file__).parent.parent))

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

import matplotlib.pyplot as plt
import seaborn as sns

from streamlit_option_menu import option_menu

# Configuración de la página
st.set_page_config(
    page_title="Mental Health Analysis",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS personalizados
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #424242;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #1E88E5;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Rutas del proyecto
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'
MODELS_DIR = BASE_DIR / 'models'
RESULTS_DIR = BASE_DIR / 'results'
FIGURES_DIR = BASE_DIR / 'figures'

# Funciones auxiliares
@st.cache_data
def load_data():
    """Carga el dataset original"""
    data_path = DATA_DIR / 'Mental Health Dataset.csv'
    if data_path.exists():
        df = pd.read_csv(data_path, low_memory=False)
        return df
    return None

@st.cache_data
def load_processed_data():
    """Carga datos preprocesados"""
    files = ['mental_health_scaled.csv', 'mental_health_encoded.csv', 'mental_health_procesado.csv']
    for file in files:
        path = DATA_DIR / file
        if path.exists():
            return pd.read_csv(path)
    return None

@st.cache_resource
def load_model():
    """Carga el modelo entrenado"""
    model_path = MODELS_DIR / 'random_forest_model_latest.pkl'
    if model_path.exists():
        with open(model_path, 'rb') as f:
            return pickle.load(f)
    return None

@st.cache_data
def load_results():
    """Carga resultados del modelo"""
    results_path = RESULTS_DIR / 'results_latest.json'
    if results_path.exists():
        with open(results_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None

def main():
    """Función principal de la aplicación"""

    # Header
    st.markdown('<p class="main-header">🧠 Análisis de Salud Mental</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Predicción con Random Forest e Análisis Interactivo</p>', unsafe_allow_html=True)

    # Menú lateral
    with st.sidebar:
        st.image("https://img.icons8.com/color/96/000000/mental-health.png", width=100)
        st.title("Navegación")

        selected = option_menu(
            menu_title=None,
            options=["🏠 Inicio", "📊 Exploración de Datos", "📈 Análisis de Variables",
                     "🤖 Modelo ML", "🎯 Predicciones", "📉 Importancia de Features"],
            icons=["house", "bar-chart", "graph-up", "robot", "bullseye", "star"],
            default_index=0,
            styles={
                "container": {"padding": "0!important", "background-color": "#fafafa"},
                "icon": {"color": "#1E88E5", "font-size": "20px"},
                "nav-link": {"font-size": "16px", "text-align": "left", "margin": "0px"},
                "nav-link-selected": {"background-color": "#1E88E5"},
            }
        )

        st.markdown("---")
        st.markdown("### ℹ️ Información")
        st.info("Dataset: Mental Health\nRegistros: 292,364\nVariables: 17")

    # Contenido según selección
    if selected == "🏠 Inicio":
        page_inicio()
    elif selected == "📊 Exploración de Datos":
        page_exploracion()
    elif selected == "📈 Análisis de Variables":
        page_analisis_variables()
    elif selected == "🤖 Modelo ML":
        page_modelo()
    elif selected == "🎯 Predicciones":
        page_predicciones()
    elif selected == "📉 Importancia de Features":
        page_importancia()

def page_inicio():
    """Página de inicio"""
    st.header("👋 Bienvenido al Análisis de Salud Mental")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### 🎯 Objetivo del Proyecto
        
        Este proyecto utiliza **Machine Learning** para predecir problemas de salud mental
        basándose en diversos factores:
        
        - 👤 Datos demográficos (género, país, ocupación)
        - 🏠 Factores ambientales (días en interiores)
        - 💼 Factores laborales (trabajo remoto, historia familiar)
        - 😟 Indicadores de salud mental (estrés, cambios de hábitos, oscilaciones de humor)
        
        ### 🤖 Modelo Utilizado
        
        **Random Forest Classifier** con optimización de hiperparámetros mediante GridSearchCV.
        """)

    with col2:
        st.markdown("""
        ### 📊 Características de la Aplicación
        
        - **Exploración Interactiva**: Visualiza distribuciones y estadísticas
        - **Análisis de Variables**: Descubre cómo influyen en problemas de salud mental
        - **Modelo ML**: Entrena y evalúa el modelo Random Forest
        - **Predicciones**: Realiza predicciones individuales
        - **Importancia de Features**: Identifica variables más influyentes
        
        ### 🚀 Inicio Rápido
        
        1. 📊 Explora los datos
        2. 📈 Analiza las variables
        3. 🤖 Revisa el modelo entrenado
        4. 🎯 Haz predicciones
        """)

    st.markdown("---")

    # Estadísticas rápidas
    df = load_data()
    if df is not None:
        st.subheader("📈 Estadísticas Rápidas del Dataset")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total de Registros", f"{len(df):,}")

        with col2:
            st.metric("Variables", len(df.columns))

        with col3:
            missing = df.isnull().sum().sum()
            st.metric("Valores Faltantes", f"{missing:,}")

        with col4:
            duplicates = df.duplicated().sum()
            st.metric("Duplicados", f"{duplicates:,}")

def page_exploracion():
    """Página de exploración de datos"""
    st.header("📊 Exploración de Datos")

    df = load_data()

    if df is None:
        st.error("❌ No se pudo cargar el dataset. Verifica que 'Mental Health Dataset.csv' esté en la carpeta 'data/'")
        return

    tab1, tab2, tab3, tab4 = st.tabs(["📋 Vista General", "📊 Distribuciones", "🔍 Correlaciones", "📈 Estadísticas"])

    with tab1:
        st.subheader("Vista General del Dataset")

        col1, col2 = st.columns([2, 1])

        with col1:
            st.write("**Primeras 10 filas:**")
            st.dataframe(df.head(10), use_container_width=True)

        with col2:
            st.write("**Información del Dataset:**")
            st.write(f"- Filas: {len(df):,}")
            st.write(f"- Columnas: {len(df.columns)}")
            st.write(f"- Memoria: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

            st.write("\n**Tipos de Datos:**")
            types_df = df.dtypes.value_counts().to_frame('Cantidad')
            st.dataframe(types_df)

    with tab2:
        st.subheader("Distribución de Variables")

        # Seleccionar variable
        col_type = st.radio("Tipo de variable:", ["Categórica", "Todas"], horizontal=True)

        if col_type == "Categórica":
            cat_cols = df.select_dtypes(include=['object']).columns.tolist()
            if 'Timestamp' in cat_cols:
                cat_cols.remove('Timestamp')

            selected_col = st.selectbox("Selecciona una variable:", cat_cols)

            if selected_col:
                col1, col2 = st.columns(2)

                with col1:
                    # Gráfico de barras
                    value_counts = df[selected_col].value_counts().head(10)
                    fig = px.bar(
                        x=value_counts.index,
                        y=value_counts.values,
                        labels={'x': selected_col, 'y': 'Frecuencia'},
                        title=f'Top 10 valores de {selected_col}',
                        color=value_counts.values,
                        color_continuous_scale='Blues'
                    )
                    fig.update_layout(showlegend=False)
                    st.plotly_chart(fig, use_container_width=True)

                with col2:
                    # Tabla de frecuencias
                    freq_table = df[selected_col].value_counts().head(10).to_frame('Frecuencia')
                    freq_table['Porcentaje (%)'] = (freq_table['Frecuencia'] / len(df) * 100).round(2)
                    st.write("**Tabla de Frecuencias:**")
                    st.dataframe(freq_table, use_container_width=True)

                # Gráfico de pastel
                fig_pie = px.pie(
                    names=value_counts.index,
                    values=value_counts.values,
                    title=f'Distribución de {selected_col}',
                    hole=0.4
                )
                st.plotly_chart(fig_pie, use_container_width=True)

    with tab3:
        st.subheader("Matriz de Correlaciones")
        st.info("Esta sección mostrará correlaciones una vez que los datos estén codificados numéricamente.")

        df_processed = load_processed_data()

        if df_processed is not None:
            # Seleccionar solo columnas numéricas
            numeric_cols = df_processed.select_dtypes(include=[np.number]).columns.tolist()

            if len(numeric_cols) > 0:
                # Calcular correlación
                corr_matrix = df_processed[numeric_cols].corr()

                # Mapa de calor interactivo
                fig = px.imshow(
                    corr_matrix,
                    labels=dict(color="Correlación"),
                    x=corr_matrix.columns,
                    y=corr_matrix.columns,
                    color_continuous_scale='RdBu_r',
                    zmin=-1, zmax=1,
                    title="Matriz de Correlación"
                )
                fig.update_layout(width=800, height=800)
                st.plotly_chart(fig, use_container_width=True)

                # Correlaciones más fuertes con el target
                if 'Mental_Health_History_encoded' in numeric_cols:
                    st.subheader("Correlaciones con Variable Objetivo")
                    target_corr = corr_matrix['Mental_Health_History_encoded'].sort_values(ascending=False)
                    target_corr = target_corr[target_corr.index != 'Mental_Health_History_encoded']

                    fig_bar = px.bar(
                        x=target_corr.values[:10],
                        y=target_corr.index[:10],
                        orientation='h',
                        labels={'x': 'Correlación', 'y': 'Variable'},
                        title='Top 10 Variables Correlacionadas con Problemas de Salud Mental',
                        color=target_corr.values[:10],
                        color_continuous_scale='RdYlGn_r'
                    )
                    st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.warning("⚠️ Datos preprocesados no encontrados. Ejecuta primero el notebook de preprocesamiento.")

    with tab4:
        st.subheader("Estadísticas Descriptivas")

        # Estadísticas de variables categóricas
        st.write("**Variables Categóricas:**")
        cat_cols = df.select_dtypes(include=['object']).columns.tolist()
        if 'Timestamp' in cat_cols:
            cat_cols.remove('Timestamp')

        stats_cat = pd.DataFrame({
            'Variable': cat_cols,
            'Valores Únicos': [df[col].nunique() for col in cat_cols],
            'Moda': [df[col].mode()[0] if len(df[col].mode()) > 0 else None for col in cat_cols],
            'Valores Faltantes': [df[col].isnull().sum() for col in cat_cols]
        })

        st.dataframe(stats_cat, use_container_width=True)

def page_analisis_variables():
    """Página de análisis de variables vs target"""
    st.header("📈 Análisis de Variables vs Variable Objetivo")

    df = load_data()

    if df is None:
        st.error("❌ No se pudo cargar el dataset.")
        return

    st.markdown("""
    Esta sección permite analizar **cómo cada variable influye** en la variable objetivo 
    (problemas de salud mental).
    """)

    # Seleccionar variable objetivo
    target_options = ['Mental_Health_History', 'treatment']
    target_col = st.selectbox("📌 Selecciona la variable objetivo:", target_options)

    if target_col not in df.columns:
        st.error(f"La variable {target_col} no se encuentra en el dataset.")
        return

    st.markdown("---")

    # Seleccionar variable para analizar
    cat_cols = df.select_dtypes(include=['object']).columns.tolist()
    if 'Timestamp' in cat_cols:
        cat_cols.remove('Timestamp')
    if target_col in cat_cols:
        cat_cols.remove(target_col)

    selected_var = st.selectbox("🔍 Selecciona una variable para analizar su influencia:", cat_cols)

    if selected_var:
        col1, col2 = st.columns(2)

        with col1:
            # Gráfico de barras agrupadas
            cross_tab = pd.crosstab(df[selected_var], df[target_col], normalize='index') * 100

            fig = go.Figure()
            for col in cross_tab.columns:
                fig.add_trace(go.Bar(
                    name=str(col),
                    x=cross_tab.index,
                    y=cross_tab[col],
                    text=cross_tab[col].round(1),
                    textposition='auto',
                ))

            fig.update_layout(
                title=f'Distribución de {target_col} por {selected_var} (%)',
                xaxis_title=selected_var,
                yaxis_title='Porcentaje (%)',
                barmode='group',
                height=500
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Tabla de contingencia
            st.write("**Tabla de Contingencia:**")
            contingency = pd.crosstab(df[selected_var], df[target_col], margins=True)
            st.dataframe(contingency, use_container_width=True)

            # Porcentajes
            st.write("**Porcentajes por fila:**")
            pct_table = pd.crosstab(df[selected_var], df[target_col], normalize='index') * 100
            pct_table = pct_table.round(2)
            st.dataframe(pct_table, use_container_width=True)

        # Gráfico de mosaico/heatmap
        st.subheader("Mapa de Calor de Frecuencias")

        # Crear matriz de frecuencias
        freq_matrix = pd.crosstab(df[selected_var], df[target_col])

        fig_heat = px.imshow(
            freq_matrix,
            labels=dict(x=target_col, y=selected_var, color="Frecuencia"),
            x=freq_matrix.columns,
            y=freq_matrix.index,
            color_continuous_scale='YlOrRd',
            title=f'Frecuencias: {selected_var} vs {target_col}',
            text_auto=True
        )
        fig_heat.update_layout(height=400)
        st.plotly_chart(fig_heat, use_container_width=True)

        # Análisis estadístico
        st.subheader("📊 Análisis Estadístico")

        # Chi-cuadrado test
        try:
            from scipy.stats import chi2_contingency

            chi2, p_value, dof, expected = chi2_contingency(freq_matrix)

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Chi-cuadrado", f"{chi2:.2f}")

            with col2:
                st.metric("P-valor", f"{p_value:.4f}")

            with col3:
                if p_value < 0.05:
                    st.success("✅ Relación Significativa (p < 0.05)")
                else:
                    st.warning("⚠️ No Significativa (p ≥ 0.05)")

            st.info(f"""
            **Interpretación:**
            - **Chi-cuadrado = {chi2:.2f}**: Mide la diferencia entre frecuencias observadas y esperadas
            - **P-valor = {p_value:.4f}**: {'Hay evidencia estadística de que estas variables están relacionadas' if p_value < 0.05 else 'No hay suficiente evidencia de relación estadística'}
            """)

        except Exception as e:
            st.warning(f"No se pudo realizar el test chi-cuadrado: {e}")

def page_modelo():
    """Página del modelo ML"""
    st.header("🤖 Modelo de Machine Learning")

    results = load_results()
    model = load_model()

    if results is None and model is None:
        st.warning("""
        ⚠️ **Modelo no encontrado**
        
        El modelo aún no ha sido entrenado. Para entrenar el modelo:
        
        1. Ejecuta el notebook de preprocesamiento: `notebooks/EDA_Preprocesamiento_MentalHealth.ipynb`
        2. Ejecuta el script de entrenamiento: `python src/ml_random_forest.py`
        """)
        return

    tab1, tab2, tab3 = st.tabs(["📊 Métricas", "⚙️ Configuración", "📈 Visualizaciones"])

    with tab1:
        if results:
            st.subheader("Rendimiento del Modelo")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                acc = results.get('accuracy', 0)
                st.metric("Accuracy", f"{acc:.2%}", delta=f"{(acc-0.5):.2%}")

            with col2:
                prec = results.get('precision', 0)
                st.metric("Precision", f"{prec:.2%}")

            with col3:
                rec = results.get('recall', 0)
                st.metric("Recall", f"{rec:.2%}")

            with col4:
                f1 = results.get('f1_score', 0)
                st.metric("F1-Score", f"{f1:.2%}")

            if 'roc_auc' in results and results['roc_auc']:
                st.metric("ROC AUC", f"{results['roc_auc']:.4f}")

            st.markdown("---")

            # Reporte de clasificación
            if 'classification_report' in results:
                st.subheader("Reporte de Clasificación Detallado")

                report = results['classification_report']

                # Convertir a DataFrame
                report_df = pd.DataFrame(report).transpose()

                # Formatear
                if 'support' in report_df.columns:
                    report_df['support'] = report_df['support'].astype(int)

                st.dataframe(report_df.style.format({
                    'precision': '{:.2%}',
                    'recall': '{:.2%}',
                    'f1-score': '{:.2%}'
                }), use_container_width=True)

    with tab2:
        if results and 'best_params' in results:
            st.subheader("⚙️ Hiperparámetros Óptimos")

            params = results['best_params']

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Configuración del Modelo:**")
                for param, value in list(params.items())[:len(params)//2]:
                    st.write(f"- **{param}**: `{value}`")

            with col2:
                st.write("**Configuración Adicional:**")
                for param, value in list(params.items())[len(params)//2:]:
                    st.write(f"- **{param}**: `{value}`")

            st.info("""
            **ℹ️ Nota:** Estos hiperparámetros fueron optimizados usando GridSearchCV
            con validación cruzada de 5 folds.
            """)

    with tab3:
        st.subheader("📈 Visualizaciones del Modelo")

        # Mostrar imágenes de las carpetas figures/
        if FIGURES_DIR.exists():
            figures = list(FIGURES_DIR.glob('*.png'))

            if figures:
                # Matriz de confusión
                cm_path = FIGURES_DIR / 'confusion_matrix.png'
                if cm_path.exists():
                    st.image(str(cm_path), caption="Matriz de Confusión", use_container_width=True)

                col1, col2 = st.columns(2)

                # Importancia Gini
                gini_path = FIGURES_DIR / 'feature_importance_gini.png'
                if gini_path.exists():
                    with col1:
                        st.image(str(gini_path), caption="Importancia de Features (Gini)",
                                use_container_width=True)

                # Importancia Permutation
                perm_path = FIGURES_DIR / 'feature_importance_permutation.png'
                if perm_path.exists():
                    with col2:
                        st.image(str(perm_path), caption="Importancia de Features (Permutation)",
                                use_container_width=True)

                # ROC Curve
                roc_path = FIGURES_DIR / 'roc_curve.png'
                if roc_path.exists():
                    st.image(str(roc_path), caption="Curva ROC", use_container_width=True)
            else:
                st.warning("No se encontraron visualizaciones. Ejecuta el script de entrenamiento.")
        else:
            st.warning("La carpeta 'figures/' no existe. Ejecuta el script de entrenamiento.")

def page_predicciones():
    """Página de predicciones"""
    st.header("🎯 Realizar Predicciones")

    model = load_model()
    results = load_results()

    if model is None:
        st.error("❌ El modelo no ha sido entrenado. Ejecuta `python src/ml_random_forest.py` primero.")
        return

    st.markdown("""
    Ingresa los valores de las variables para predecir si una persona tiene problemas de salud mental.
    """)

    st.markdown("---")

    # Formulario de predicción
    with st.form("prediction_form"):
        st.subheader("📝 Ingresa los datos")

        col1, col2, col3 = st.columns(3)

        with col1:
            gender = st.selectbox("Género:", ["Male", "Female"])
            occupation = st.selectbox("Ocupación:", ["Corporate", "Business", "Student", "Housewife", "Others"])
            self_employed = st.selectbox("Auto-empleado:", ["Yes", "No"])

        with col2:
            family_history = st.selectbox("Historia familiar:", ["Yes", "No"])
            days_indoors = st.selectbox("Días en interiores:",
                                       ["Go out Every day", "1-14 days", "15-30 days",
                                        "31-60 days", "More than 2 months"])
            growing_stress = st.selectbox("Estrés creciente:", ["Yes", "No", "Maybe"])

        with col3:
            changes_habits = st.selectbox("Cambios en hábitos:", ["Yes", "No", "Maybe"])
            mood_swings = st.selectbox("Oscilaciones de humor:", ["Low", "Medium", "High"])
            coping_struggles = st.selectbox("Dificultades de afrontamiento:", ["Yes", "No"])

        col4, col5 = st.columns(2)

        with col4:
            work_interest = st.selectbox("Interés en el trabajo:", ["Yes", "No", "Maybe"])
            social_weakness = st.selectbox("Debilidad social:", ["Yes", "No", "Maybe"])

        with col5:
            mental_health_interview = st.selectbox("Entrevista de salud mental:", ["Yes", "No", "Maybe"])
            care_options = st.selectbox("Opciones de cuidado:", ["Yes", "No", "Not sure"])

        submitted = st.form_submit_button("🔮 Predecir", use_container_width=True)

        if submitted:
            st.success("✅ Predicción realizada (funcionalidad en desarrollo)")
            st.info("""
            **Nota:** Para hacer predicciones reales, necesitas:
            1. Codificar los valores categóricos igual que en el entrenamiento
            2. Escalar los valores
            3. Usar las features en el orden correcto
            
            Consulta `src/predict.py` para ver un ejemplo completo.
            """)

def page_importancia():
    """Página de importancia de features"""
    st.header("📉 Importancia de Variables")

    results = load_results()

    if results is None or 'feature_importance_gini' not in results:
        st.warning("⚠️ Resultados no disponibles. Entrena el modelo primero.")
        return

    st.markdown("""
    Esta sección muestra **qué variables tienen mayor influencia** en la predicción
    de problemas de salud mental.
    """)

    tab1, tab2, tab3 = st.tabs(["📊 Importancia Gini", "🔄 Importancia Permutación", "📈 Comparación"])

    with tab1:
        st.subheader("Importancia de Features (Método Gini)")

        if 'feature_importance_gini' in results:
            gini_data = results['feature_importance_gini']
            features = [f.replace('_encoded', '') for f in gini_data['features'][:15]]
            importances = gini_data['importances'][:15]

            # Gráfico interactivo
            fig = px.bar(
                x=importances,
                y=features,
                orientation='h',
                labels={'x': 'Importancia', 'y': 'Variable'},
                title='Top 15 Variables Más Importantes (Gini)',
                color=importances,
                color_continuous_scale='Viridis'
            )
            fig.update_layout(yaxis={'categoryorder': 'total ascending'}, height=600)
            st.plotly_chart(fig, use_container_width=True)

            # Tabla
            st.subheader("Tabla de Importancia")
            imp_df = pd.DataFrame({
                'Variable': features,
                'Importancia': importances,
                'Importancia (%)': np.array(importances) / sum(importances) * 100
            })
            imp_df['Importancia (%)'] = imp_df['Importancia (%)'].round(2)
            st.dataframe(imp_df, use_container_width=True)

    with tab2:
        st.subheader("Importancia de Features (Permutación)")

        if 'feature_importance_permutation' in results:
            perm_data = results['feature_importance_permutation']
            features = [f.replace('_encoded', '') for f in perm_data['features'][:15]]
            importances_mean = perm_data['importances_mean'][:15]
            importances_std = perm_data['importances_std'][:15]

            # Gráfico con barras de error
            fig = go.Figure()
            fig.add_trace(go.Bar(
                y=features,
                x=importances_mean,
                error_x=dict(type='data', array=importances_std),
                orientation='h',
                marker=dict(
                    color=importances_mean,
                    colorscale='Plasma',
                    showscale=True
                )
            ))

            fig.update_layout(
                title='Top 15 Variables Más Importantes (Permutación)',
                xaxis_title='Importancia',
                yaxis_title='Variable',
                yaxis={'categoryorder': 'total ascending'},
                height=600
            )
            st.plotly_chart(fig, use_container_width=True)

            # Tabla
            st.subheader("Tabla de Importancia con Intervalos de Confianza")
            imp_df = pd.DataFrame({
                'Variable': features,
                'Importancia': importances_mean,
                'Desv. Estándar': importances_std
            })
            st.dataframe(imp_df, use_container_width=True)

    with tab3:
        st.subheader("Comparación de Métodos")

        if 'feature_importance_gini' in results and 'feature_importance_permutation' in results:
            # Crear comparación
            gini_data = results['feature_importance_gini']
            perm_data = results['feature_importance_permutation']

            # Tomar top 10
            top_n = 10

            gini_features = [f.replace('_encoded', '') for f in gini_data['features'][:top_n]]
            gini_imp = gini_data['importances'][:top_n]

            perm_features = [f.replace('_encoded', '') for f in perm_data['features'][:top_n]]
            perm_imp = perm_data['importances_mean'][:top_n]

            # Gráfico de comparación
            fig = go.Figure()

            fig.add_trace(go.Bar(
                name='Gini',
                y=gini_features,
                x=gini_imp,
                orientation='h',
                marker=dict(color='#1E88E5')
            ))

            fig.add_trace(go.Bar(
                name='Permutación',
                y=perm_features,
                x=perm_imp,
                orientation='h',
                marker=dict(color='#FFA726')
            ))

            fig.update_layout(
                title='Comparación: Top 10 Variables (Gini vs Permutación)',
                xaxis_title='Importancia',
                yaxis_title='Variable',
                barmode='group',
                height=600
            )

            st.plotly_chart(fig, use_container_width=True)

            st.info("""
            **ℹ️ Interpretación:**
            - **Gini Importance**: Basado en la reducción de impureza (rápido de calcular)
            - **Permutation Importance**: Basado en el impacto en el rendimiento (más robusto)
            - Variables que aparecen en ambos top 10 son las más influyentes
            """)

if __name__ == "__main__":
    main()

