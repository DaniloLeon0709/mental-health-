# Frontend - Mental Health Predictor

## Descripción

Interfaz web moderna e interactiva para el predictor de salud mental. Desarrollada con Bootstrap 5.3.2, Chart.js 4.4.0 y JavaScript ES6.

## Características

### Diseño
- Bootstrap 5.3.2 para diseño responsive
- Compatible con móviles, tablets y escritorio
- Animaciones CSS3
- Bootstrap Icons para iconografía

### Funcionalidades

1. **Página de Inicio**: Resumen del proyecto, métricas del modelo y gráfico de variables importantes
2. **Predictor**: Formulario interactivo con 15 variables que genera predicción y recomendaciones
3. **Análisis**: Gráficos de importancia de variables, matriz de confusión y explorador interactivo
4. **Insights**: Hallazgos del modelo, recomendaciones y estadísticas

## Estructura de Archivos

```
frontend/
├── index.html              # Página principal (SPA)
├── css/
│   └── styles.css         # Estilos personalizados
├── js/
│   ├── data.js           # Datos del modelo
│   ├── charts.js         # Gráficos con Chart.js
│   ├── predictor.js      # Lógica de predicción
│   └── main.js           # Navegación y utilidades
└── README.md             # Este archivo
```

## Uso

### Opción 1: Abrir directamente

Navega a la carpeta `frontend/` y abre `index.html` en tu navegador.

### Opción 2: Servidor local (Recomendado)

**Con Python:**
```bash
cd frontend
python -m http.server 8000
```
Luego abre http://localhost:8000

**Con Node.js:**
```bash
cd frontend
npx http-server -p 8000
```

## Descripción de Archivos

### HTML
- **index.html**: Aplicación de página única (SPA) con 4 secciones principales. Incluye navbar responsive, formulario de predicción, contenedores para gráficos y cards de información.

### CSS
- **styles.css**: Estilos personalizados incluyendo animaciones, transiciones, estilos para cards, formularios y gráficos. Define variables de colores y clases utilitarias.

### JavaScript

**data.js**
- Contiene los datos del modelo (métricas, importancia de variables, matriz de confusión)
- Define funciones helper: `getFeatureImportance()`, `getTopFeatures()`, `getRiskLevel()`, `simulatePrediction()`
- Incluye descripciones de variables y recomendaciones por nivel de riesgo

**charts.js**
- Configura Chart.js con estilos predeterminados
- Inicializa todos los gráficos: doughnut, bar, radar charts
- Funciones principales: `initTopVariablesChart()`, `initFeatureImportanceChart()`, `createProbabilityChart()`, `updateVariableInfo()`

**predictor.js**
- Maneja el formulario de predicción
- Procesa respuestas del usuario con `handlePrediction()`
- Muestra resultados visuales con `displayPredictionResults()`
- Genera factores de riesgo y recomendaciones personalizadas

**main.js**
- Inicializa la aplicación
- Gestiona navegación entre secciones con `showSection()` y `navigateToSection()`
- Implementa animaciones de scroll
- Inicializa tooltips y popovers de Bootstrap

## Tecnologías

- **Bootstrap 5.3.2**: Framework CSS
- **Bootstrap Icons 1.11.2**: Iconografía
- **Chart.js 4.4.0**: Librería de gráficos
- **JavaScript ES6**: Sintaxis moderna

## Flujo de Usuario

1. Usuario accede a la página y ve resumen del modelo
2. Navega a sección "Predictor" y completa formulario con 15 variables
3. Sistema analiza respuestas y genera predicción (No/Yes/Maybe)
4. Muestra resultados con nivel de confianza, gráfico de probabilidades, factores de riesgo y recomendaciones
5. Usuario puede explorar sección "Análisis" para ver gráficos interactivos
6. Sección "Insights" muestra hallazgos generales del modelo

## Gráficos Implementados

1. Doughnut Chart - Top 5 variables importantes
2. Horizontal Bar Chart - Importancia de todas las variables
3. Radar Chart - Rendimiento por clase
4. Bar Chart - Distribución del dataset
5. Bar Chart - Probabilidades de predicción
6. Doughnut Chart - Impacto de variable individual

Todos los gráficos son interactivos (tooltips al pasar el mouse) y responsive.

## Personalización

### Cambiar colores
Edita las variables CSS en `css/styles.css`:
```css
:root {
    --primary-color: #0d6efd;
    --success-color: #198754;
    --warning-color: #ffc107;
    --danger-color: #dc3545;
}
```

### Modificar datos del modelo
Edita el objeto `modelData` en `js/data.js`.

### Agregar nueva sección
1. Añade HTML en `index.html` con clase `section-content`
2. Añade link en navbar con atributo `data-section`
3. La navegación se gestiona automáticamente

## Notas Técnicas

- Aplicación SPA sin recarga de página
- Todos los archivos JS usan "use strict" y directivas JSHint
- Compatible con ES6 (const, let, arrow functions, template literals)
- Predicción simulada basada en heurística de las variables más importantes
- Sistema de recomendaciones adaptado según nivel de riesgo (Alto/Medio/Bajo)

## Compatibilidad

La aplicación funciona en navegadores modernos que soporten ES6:
- Chrome 51+
- Firefox 54+
- Safari 10+
- Edge 15+

## Desarrollo

Para modificar o extender la aplicación:
1. Familiarízate con la estructura de archivos
2. Revisa `data.js` para entender el flujo de datos
3. Cada archivo JS tiene comentarios explicativos
4. Usa las herramientas de desarrollador del navegador para debugging

