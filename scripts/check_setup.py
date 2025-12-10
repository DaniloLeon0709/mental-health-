"""
Script de verificación del proyecto
Verifica que todo esté configurado correctamente
"""

import sys
from pathlib import Path

print('='*70)
print('VERIFICACIÓN DEL PROYECTO - ANÁLISIS DE SALUD MENTAL')
print('='*70)
print()

# 1. Verificar estructura de archivos
print('1. Verificando estructura de carpetas y archivos...')
base_dir = Path(__file__).parent.parent

required_dirs = {
    'data': base_dir / 'data',
    'notebooks': base_dir / 'notebooks',
    'src': base_dir / 'src',
    'docs': base_dir / 'docs',
    'app': base_dir / 'app',
    'scripts': base_dir / 'scripts'
}

required_files = {
    'Dataset': base_dir / 'data' / 'Mental Health Dataset.csv',
    'Notebook': base_dir / 'notebooks' / 'EDA_Preprocesamiento_MentalHealth.ipynb',
    'Script ML': base_dir / 'src' / 'ml_random_forest.py',
    'Predicciones': base_dir / 'src' / 'predict.py',
    'App Web': base_dir / 'app' / 'app.py',
    'README': base_dir / 'docs' / 'README.md'
}

missing_dirs = []
for name, path in required_dirs.items():
    if path.exists():
        print(f'   ✓ {name}/')
    else:
        print(f'   ✗ {name}/ - FALTANTE')
        missing_dirs.append(name)

print()
missing_files = []
for name, file_path in required_files.items():
    if file_path.exists():
        print(f'   ✓ {name}')
    else:
        print(f'   ✗ {name} - FALTANTE')
        missing_files.append(name)

if missing_files or missing_dirs:
    print(f'\n   ⚠ Archivos/carpetas faltantes: {len(missing_files) + len(missing_dirs)}')
else:
    print(f'\n   ✓ Estructura del proyecto correcta')

# 2. Verificar dependencias
print('\n2. Verificando dependencias...')
dependencies = {
    'pandas': 'pandas',
    'numpy': 'numpy',
    'matplotlib': 'matplotlib',
    'seaborn': 'seaborn',
    'sklearn': 'scikit-learn',
    'streamlit': 'streamlit',
    'plotly': 'plotly'
}

missing_deps = []
for module, package in dependencies.items():
    try:
        __import__(module)
        print(f'   ✓ {package}')
    except ImportError:
        print(f'   ✗ {package} - NO INSTALADO')
        missing_deps.append(package)

if missing_deps:
    print(f'\n   ⚠ Dependencias faltantes: {", ".join(missing_deps)}')
    print(f'   Ejecuta: pip install -r requirements.txt')
else:
    print(f'\n   ✓ Todas las dependencias instaladas')

# 3. Verificar datos preprocesados
print('\n3. Verificando datos preprocesados...')
data_dir = base_dir / 'data'
preprocessed_files = [
    'mental_health_procesado.csv',
    'mental_health_encoded.csv',
    'mental_health_scaled.csv'
]

found_preprocessed = False
for file in preprocessed_files:
    if (data_dir / file).exists():
        print(f'   ✓ {file}')
        found_preprocessed = True
    else:
        print(f'   ✗ {file} - No encontrado')

if not found_preprocessed:
    print(f'\n   ⚠ No se encontraron datos preprocesados')
    print(f'   Ejecuta el notebook: notebooks/EDA_Preprocesamiento_MentalHealth.ipynb')
else:
    print(f'\n   ✓ Datos preprocesados disponibles')

# 4. Verificar modelo entrenado
print('\n4. Verificando modelo entrenado...')
models_dir = base_dir / 'models'
model_file = models_dir / 'random_forest_model_latest.pkl'

if model_file.exists():
    print(f'   ✓ Modelo encontrado: {model_file.name}')

    # Verificar resultados
    results_dir = base_dir / 'results'
    results_file = results_dir / 'results_latest.json'

    if results_file.exists():
        print(f'   ✓ Resultados encontrados: {results_file.name}')

        # Cargar y mostrar métricas
        try:
            import json
            with open(results_file, 'r', encoding='utf-8') as f:
                results = json.load(f)

            print(f'\n   Métricas del modelo:')
            print(f'     Accuracy:  {results.get("accuracy", 0):.4f}')
            print(f'     Precision: {results.get("precision", 0):.4f}')
            print(f'     Recall:    {results.get("recall", 0):.4f}')
            print(f'     F1-Score:  {results.get("f1_score", 0):.4f}')
        except Exception as e:
            print(f'   ⚠ Error al leer resultados: {e}')
    else:
        print(f'   ✗ Resultados no encontrados')
else:
    print(f'   ✗ Modelo no encontrado')
    print(f'   Ejecuta: python src/ml_random_forest.py')

# 5. Verificar visualizaciones
print('\n5. Verificando visualizaciones...')
figures_dir = base_dir / 'figures'
expected_figures = [
    'confusion_matrix.png',
    'feature_importance_gini.png',
    'feature_importance_permutation.png'
]

if figures_dir.exists():
    found_figures = 0
    for fig in expected_figures:
        if (figures_dir / fig).exists():
            print(f'   ✓ {fig}')
            found_figures += 1
        else:
            print(f'   ✗ {fig} - No encontrado')

    if found_figures == 0:
        print(f'\n   ⚠ No se encontraron visualizaciones')
        print(f'   Se generarán al ejecutar src/ml_random_forest.py')
    else:
        print(f'\n   ✓ {found_figures}/{len(expected_figures)} visualizaciones disponibles')
else:
    print(f'   ✗ Directorio figures/ no existe')
    print(f'   Se creará al ejecutar src/ml_random_forest.py')

# Resumen final
print('\n' + '='*70)
print('RESUMEN')
print('='*70)

all_ok = (
    len(missing_files) == 0 and
    len(missing_dirs) == 0 and
    len(missing_deps) == 0 and
    found_preprocessed
)

if all_ok:
    print('✓ El proyecto está correctamente configurado')

    if model_file.exists():
        print('✓ Modelo ya entrenado y listo para usar')
        print('\nPróximos pasos:')
        print('  - Revisar visualizaciones en figures/')
        print('  - Ejecutar app web: streamlit run app/app.py')
        print('  - Hacer predicciones: python src/predict.py')
    else:
        print('\nPróximos pasos:')
        print('  1. Ejecutar: python src/ml_random_forest.py')
        print('  2. Ejecutar app: streamlit run app/app.py')
        print('  3. Hacer predicciones: python src/predict.py')
else:
    print('⚠ El proyecto requiere configuración adicional')
    print('\nPróximos pasos:')

    if missing_deps:
        print(f'  1. Instalar dependencias: pip install -r requirements.txt')

    if not found_preprocessed:
        print(f'  2. Preprocesar datos:')
        print(f'     • python src/preprocesamiento.py  (rápido)')
        print(f'     • jupyter notebook notebooks/EDA_Preprocesamiento_MentalHealth.ipynb  (interactivo)')

    print(f'  3. Entrenar modelo: python src/ml_random_forest.py')
    print(f'  4. Ejecutar app web: streamlit run app/app.py')

print('='*70)

