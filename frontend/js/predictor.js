/* jshint esversion: 6 */
/* global modelData, getRiskLevel, simulatePrediction, createProbabilityChart */
// Predictor.js - Handle prediction form and results
// ES6 Syntax

"use strict";

// Form submission handler
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('predictorForm');

    if (form) {
        form.addEventListener('submit', handlePrediction);
    }
});

// Handle prediction
async function handlePrediction(event) {
    event.preventDefault();

    // Get form data
    const formData = new FormData(event.target);
    const data = {};

    for (let [key, value] of formData.entries()) {
        data[key] = parseInt(value);
    }

    // Show loading state
    showLoadingState();

    // Simulate API call delay
    await new Promise(resolve => setTimeout(resolve, 1000));

    // Get prediction
    const result = simulatePrediction(data);

    // Display results
    displayPredictionResults(result, data);

    // Scroll to results
    document.getElementById('resultsCard').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// Show loading state
function showLoadingState() {
    const resultsCard = document.getElementById('resultsCard');
    const cardBody = resultsCard.querySelector('.card-body');

    resultsCard.style.display = 'block';

    // Update header
    const resultHeader = document.getElementById('resultHeader');
    resultHeader.className = 'card-header bg-primary text-white';
    resultHeader.innerHTML = `
        <h4 class="mb-0">
            <i class="bi bi-hourglass-split"></i>
            Analizando...
        </h4>
    `;

    // Show loading in body
    cardBody.innerHTML = `
        <div class="text-center py-5">
            <div class="spinner-border text-primary mb-3" role="status">
                <span class="visually-hidden">Cargando...</span>
            </div>
            <p class="text-muted">Analizando tus respuestas...</p>
        </div>
    `;
}

// Display prediction results
function displayPredictionResults(result, formData) {
    const { prediction, probabilities, confidence } = result;
    const classInfo = modelData.classLabels[prediction];
    const riskInfo = getRiskLevel(prediction, confidence);

    // Update result card header
    const resultHeader = document.getElementById('resultHeader');
    resultHeader.className = `card-header bg-${riskInfo.class} text-white`;
    resultHeader.innerHTML = `
        <h4 class="mb-0">
            <i class="bi bi-check-circle"></i>
            Resultado de la Evaluación
        </h4>
    `;

    // Get card body
    const resultsCard = document.getElementById('resultsCard');
    const cardBody = resultsCard.querySelector('.card-body');

    // Recreate card body content
    cardBody.innerHTML = `
        <div class="text-center mb-4">
            <div id="resultIcon" class="result-icon ${riskInfo.class} mx-auto mb-3">
                ${prediction === 0 ? '<i class="bi bi-check-circle"></i>' :
                  prediction === 1 ? '<i class="bi bi-exclamation-triangle"></i>' :
                  '<i class="bi bi-question-circle"></i>'}
            </div>
            <h3 id="resultTitle" class="mb-2">${classInfo.description}</h3>
            <p id="resultDescription" class="lead text-muted">
                ${prediction === 0 ? 'No se detectaron indicadores significativos de problemas de salud mental.' :
                  prediction === 1 ? 'Se detectaron múltiples indicadores de problemas de salud mental.' :
                  'Se detectaron algunos indicadores que requieren atención.'}
            </p>
        </div>

        <div class="row g-3">
            <div class="col-md-4">
                <div class="card bg-light border-0">
                    <div class="card-body text-center">
                        <h5 class="text-muted mb-1">Predicción</h5>
                        <h3 id="predictionClass" class="mb-0">${classInfo.name}</h3>
                    </div>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card bg-light border-0">
                    <div class="card-body text-center">
                        <h5 class="text-muted mb-1">Confianza</h5>
                        <h3 id="predictionConfidence" class="mb-0">${(confidence * 100).toFixed(1)}%</h3>
                    </div>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card bg-light border-0">
                    <div class="card-body text-center">
                        <h5 class="text-muted mb-1">Nivel de Riesgo</h5>
                        <h3 id="riskLevel" class="mb-0">${riskInfo.level}</h3>
                    </div>
                </div>
            </div>
        </div>

        <div class="mt-4">
            <h5>Distribución de Probabilidades</h5>
            <canvas id="probabilityChart"></canvas>
        </div>

        <div class="mt-4">
            <h5>
                <i class="bi bi-exclamation-triangle-fill text-warning"></i>
                Tus Factores de Riesgo
            </h5>
            <div id="riskFactors" class="mt-3">
                <!-- Populated by JS -->
            </div>
        </div>

        <div class="mt-4">
            <h5>
                <i class="bi bi-lightbulb-fill text-info"></i>
                Recomendaciones
            </h5>
            <ul id="recommendations" class="list-group mt-3">
                <!-- Populated by JS -->
            </ul>
        </div>
    `;

    // Create probability chart
    createProbabilityChart(probabilities);

    // Display risk factors
    displayRiskFactors(formData);

    // Display recommendations
    displayRecommendations(riskInfo.recommendations);

    // Show results card
    resultsCard.style.display = 'block';
}

// Display risk factors
function displayRiskFactors(formData) {
    const container = document.getElementById('riskFactors');
    const riskFactors = [];

    // Analyze each high-importance variable
    if (parseInt(formData.occupation) >= 3) {
        riskFactors.push({
            name: 'Ocupación',
            level: 'high',
            description: 'Tu tipo de ocupación puede estar afectando tu bienestar mental.'
        });
    }

    if (parseInt(formData.days_indoors) >= 3) {
        riskFactors.push({
            name: 'Días en Interiores',
            level: 'high',
            description: 'Pasas demasiado tiempo en interiores, lo cual incrementa el riesgo de aislamiento.'
        });
    }

    if (parseInt(formData.social_weakness) >= 1) {
        riskFactors.push({
            name: 'Debilidad Social',
            level: 'medium',
            description: 'Experimentas dificultades en las relaciones sociales.'
        });
    }

    if (parseInt(formData.growing_stress) >= 1) {
        riskFactors.push({
            name: 'Estrés Creciente',
            level: 'medium',
            description: 'Tus niveles de estrés están aumentando.'
        });
    }

    if (parseInt(formData.work_interest) === 0) {
        riskFactors.push({
            name: 'Bajo Interés en Trabajo',
            level: 'medium',
            description: 'Falta de motivación o interés en actividades laborales.'
        });
    }

    if (parseInt(formData.mood_swings) >= 2) {
        riskFactors.push({
            name: 'Cambios de Humor',
            level: 'medium',
            description: 'Experimentas cambios frecuentes o intensos de humor.'
        });
    }

    if (parseInt(formData.changes_habits) >= 1) {
        riskFactors.push({
            name: 'Cambios de Hábitos',
            level: 'low',
            description: 'Has experimentado cambios en tus hábitos diarios.'
        });
    }

    if (parseInt(formData.coping_struggles) >= 1) {
        riskFactors.push({
            name: 'Dificultades de Afrontamiento',
            level: 'medium',
            description: 'Tienes dificultades para manejar problemas o situaciones estresantes.'
        });
    }

    // If no risk factors
    if (riskFactors.length === 0) {
        container.innerHTML = `
            <div class="alert alert-success">
                <i class="bi bi-check-circle"></i> 
                No se identificaron factores de riesgo significativos en tu evaluación.
            </div>
        `;
        return;
    }

    // Sort by level
    const levelOrder = { high: 0, medium: 1, low: 2 };
    riskFactors.sort((a, b) => levelOrder[a.level] - levelOrder[b.level]);

    // Display risk factors
    container.innerHTML = riskFactors.map(factor => `
        <div class="risk-factor-item ${factor.level}">
            <div class="d-flex align-items-start">
                <div class="flex-shrink-0 me-3">
                    <i class="bi ${factor.level === 'high' ? 'bi-exclamation-triangle-fill' : 
                                   factor.level === 'medium' ? 'bi-exclamation-circle-fill' : 
                                   'bi-info-circle-fill'} fs-4"></i>
                </div>
                <div class="flex-grow-1">
                    <h6 class="mb-1">${factor.name}</h6>
                    <p class="mb-0 small text-muted">${factor.description}</p>
                    <span class="badge bg-${factor.level === 'high' ? 'danger' : 
                                          factor.level === 'medium' ? 'warning' : 
                                          'info'} mt-2">
                        ${factor.level === 'high' ? 'Alto Riesgo' : 
                          factor.level === 'medium' ? 'Riesgo Moderado' : 
                          'Bajo Riesgo'}
                    </span>
                </div>
            </div>
        </div>
    `).join('');
}

// Display recommendations
function displayRecommendations(recommendations) {
    const container = document.getElementById('recommendations');

    container.innerHTML = recommendations.map(rec => `
        <li class="list-group-item d-flex align-items-start">
            <div class="flex-shrink-0 me-3">
                <i class="${rec.icon} text-primary fs-4"></i>
            </div>
            <div class="flex-grow-1">
                <h6 class="mb-1">${rec.title}</h6>
                <p class="mb-0 small text-muted">${rec.description}</p>
            </div>
        </li>
    `).join('');
}

// Add visual feedback to form inputs
document.addEventListener('DOMContentLoaded', function() {
    const formSelects = document.querySelectorAll('#predictorForm select');

    formSelects.forEach(select => {
        select.addEventListener('change', function() {
            // Add checked animation
            this.classList.add('is-valid');

            // Check if form is complete
            const form = document.getElementById('predictorForm');
            const formData = new FormData(form);
            let allFilled = true;

            for (let [key, value] of formData.entries()) {
                if (!value) {
                    allFilled = false;
                    break;
                }
            }

            // Enable/disable submit button
            const submitBtn = form.querySelector('button[type="submit"]');
            if (allFilled) {
                submitBtn.classList.remove('btn-secondary');
                submitBtn.classList.add('btn-primary');
                submitBtn.disabled = false;
            }
        });
    });

    // Initially disable submit button until form is filled
    const form = document.getElementById('predictorForm');
    if (form) {
        const submitBtn = form.querySelector('button[type="submit"]');
        // Don't disable initially to allow submission
    }
});

// Add form validation
function validateForm(formData) {
    const required = [
        'occupation', 'days_indoors', 'social_weakness', 'growing_stress',
        'work_interest', 'mood_swings', 'changes_habits', 'coping_struggles',
        'gender', 'country', 'self_employed', 'family_history', 'treatment',
        'mental_health_interview', 'care_options'
    ];

    for (let field of required) {
        if (!formData[field] && formData[field] !== 0) {
            return false;
        }
    }

    return true;
}

