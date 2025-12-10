/* jshint esversion: 6 */
/* global Chart, modelData, getTopFeatures, getFeatureImportance */
// Charts.js - Chart configuration and rendering using Chart.js
// ES6 Syntax

"use strict";

// Chart.js default configuration
Chart.defaults.font.family = "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif";
Chart.defaults.font.size = 12;
Chart.defaults.color = '#666';

// Color schemes
const colors = {
    primary: '#0d6efd',
    success: '#198754',
    warning: '#ffc107',
    danger: '#dc3545',
    info: '#0dcaf0',
    gradient: {
        primary: ['#0d6efd', '#0a58ca'],
        success: ['#198754', '#157347'],
        warning: ['#ffc107', '#ffca2c'],
        danger: ['#dc3545', '#e35d6a'],
        multi: ['#0d6efd', '#198754', '#ffc107', '#dc3545', '#0dcaf0']
    }
};

// Store chart instances
const chartInstances = {};

// Initialize all charts
function initializeCharts() {
    initTopVariablesChart();
    initFeatureImportanceChart();
    initClassPerformanceChart();
    initDatasetDistributionChart();
    populateTopVariablesTable();
    initVariableSelector();
}

// Top Variables Chart (Home page)
function initTopVariablesChart() {
    const ctx = document.getElementById('topVariablesChart');
    if (!ctx) return;

    const topFeatures = getTopFeatures(5);

    chartInstances.topVariables = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: topFeatures.map(f => f.label),
            datasets: [{
                data: topFeatures.map(f => (f.importance * 100).toFixed(2)),
                backgroundColor: [
                    colors.danger,
                    colors.warning,
                    colors.primary,
                    colors.success,
                    colors.info
                ],
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 15,
                        font: { size: 11 }
                    }
                },
                title: {
                    display: true,
                    text: 'Top 5 Variables Más Importantes',
                    font: { size: 14, weight: 'bold' }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `${context.label}: ${context.parsed}%`;
                        }
                    }
                }
            }
        }
    });
}

// Feature Importance Chart (Analytics page)
function initFeatureImportanceChart() {
    const ctx = document.getElementById('featureImportanceChart');
    if (!ctx) return;

    const features = getTopFeatures(10);

    chartInstances.featureImportance = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: features.map(f => f.label),
            datasets: [{
                label: 'Importancia (%)',
                data: features.map(f => (f.importance * 100).toFixed(2)),
                backgroundColor: features.map((f, i) => {
                    const gradient = ctx.getContext('2d').createLinearGradient(0, 0, 0, 400);
                    gradient.addColorStop(0, colors.gradient.multi[i % 5]);
                    gradient.addColorStop(1, colors.gradient.multi[(i + 1) % 5]);
                    return gradient;
                }),
                borderWidth: 0,
                borderRadius: 5
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                title: {
                    display: true,
                    text: 'Importancia de Variables (Top 10)',
                    font: { size: 16, weight: 'bold' }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `Importancia: ${context.parsed.x}%`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    beginAtZero: true,
                    max: 20,
                    title: {
                        display: true,
                        text: 'Importancia (%)'
                    },
                    grid: { color: '#e9ecef' }
                },
                y: {
                    grid: { display: false }
                }
            }
        }
    });
}

// Class Performance Chart
function initClassPerformanceChart() {
    const ctx = document.getElementById('classPerformanceChart');
    if (!ctx) return;

    const report = modelData.classificationReport;

    chartInstances.classPerformance = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: ['Precision', 'Recall', 'F1-Score'],
            datasets: [
                {
                    label: 'No',
                    data: [
                        (report['0'].precision * 100).toFixed(2),
                        (report['0'].recall * 100).toFixed(2),
                        (report['0'].f1Score * 100).toFixed(2)
                    ],
                    backgroundColor: 'rgba(25, 135, 84, 0.2)',
                    borderColor: colors.success,
                    borderWidth: 2,
                    pointBackgroundColor: colors.success
                },
                {
                    label: 'Yes',
                    data: [
                        (report['1'].precision * 100).toFixed(2),
                        (report['1'].recall * 100).toFixed(2),
                        (report['1'].f1Score * 100).toFixed(2)
                    ],
                    backgroundColor: 'rgba(220, 53, 69, 0.2)',
                    borderColor: colors.danger,
                    borderWidth: 2,
                    pointBackgroundColor: colors.danger
                },
                {
                    label: 'Maybe',
                    data: [
                        (report['2'].precision * 100).toFixed(2),
                        (report['2'].recall * 100).toFixed(2),
                        (report['2'].f1Score * 100).toFixed(2)
                    ],
                    backgroundColor: 'rgba(255, 193, 7, 0.2)',
                    borderColor: colors.warning,
                    borderWidth: 2,
                    pointBackgroundColor: colors.warning
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                title: {
                    display: true,
                    text: 'Rendimiento por Clase',
                    font: { size: 14, weight: 'bold' }
                },
                legend: {
                    position: 'bottom'
                }
            },
            scales: {
                r: {
                    beginAtZero: true,
                    max: 100,
                    ticks: {
                        stepSize: 20,
                        callback: function(value) {
                            return value + '%';
                        }
                    }
                }
            }
        }
    });
}

// Dataset Distribution Chart
function initDatasetDistributionChart() {
    const ctx = document.getElementById('datasetDistributionChart');
    if (!ctx) return;

    const dist = modelData.targetDistribution;

    chartInstances.datasetDistribution = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: dist.labels,
            datasets: [{
                label: 'Cantidad de Registros',
                data: dist.values,
                backgroundColor: [
                    colors.danger,
                    colors.success,
                    colors.warning
                ],
                borderWidth: 0,
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: 'Distribución de Clases en el Dataset',
                    font: { size: 16, weight: 'bold' }
                },
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const percentage = dist.percentages[context.dataIndex];
                            return `${context.parsed.y.toLocaleString()} registros (${percentage}%)`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: 'Número de Registros'
                    },
                    ticks: {
                        callback: function(value) {
                            return value.toLocaleString();
                        }
                    }
                }
            }
        }
    });
}

// Probability Chart (for prediction results)
function createProbabilityChart(probabilities) {
    const ctx = document.getElementById('probabilityChart');
    if (!ctx) return;

    // Destroy previous chart if exists
    if (chartInstances.probability) {
        chartInstances.probability.destroy();
    }

    chartInstances.probability = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['No', 'Yes', 'Maybe'],
            datasets: [{
                label: 'Probabilidad (%)',
                data: probabilities.map(p => (p * 100).toFixed(2)),
                backgroundColor: [
                    colors.success,
                    colors.danger,
                    colors.warning
                ],
                borderWidth: 0,
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `Probabilidad: ${context.parsed.y}%`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    title: {
                        display: true,
                        text: 'Probabilidad (%)'
                    }
                }
            }
        }
    });
}

// Variable Impact Chart (for interactive explorer)
function createVariableImpactChart(variableName) {
    const ctx = document.getElementById('variableImpactChart');
    if (!ctx) return;

    // Destroy previous chart if exists
    if (chartInstances.variableImpact) {
        chartInstances.variableImpact.destroy();
    }

    const feature = modelData.featureImportance.find(f => f.name === variableName);
    if (!feature) return;

    const importance = feature.importance * 100;
    const remaining = 100 - importance;

    chartInstances.variableImpact = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: [feature.label, 'Otras Variables'],
            datasets: [{
                data: [importance.toFixed(2), remaining.toFixed(2)],
                backgroundColor: [colors.primary, '#e9ecef'],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: `Impacto de ${feature.label} en la Predicción`,
                    font: { size: 16, weight: 'bold' }
                },
                legend: {
                    position: 'bottom'
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `${context.label}: ${context.parsed}%`;
                        }
                    }
                }
            }
        }
    });
}

// Populate top variables table
function populateTopVariablesTable() {
    const tbody = document.getElementById('topVariablesTable');
    if (!tbody) return;

    const topFeatures = getTopFeatures(5);

    tbody.innerHTML = topFeatures.map((feature, index) => `
        <tr>
            <td>
                <span class="badge ${index < 3 ? 'bg-warning' : 'bg-secondary'}">
                    ${index + 1}
                </span>
            </td>
            <td>${feature.label}</td>
            <td>
                <div class="progress" style="height: 20px;">
                    <div class="progress-bar bg-primary" role="progressbar" 
                         style="width: ${(feature.importance * 100).toFixed(2)}%"
                         aria-valuenow="${(feature.importance * 100).toFixed(2)}" 
                         aria-valuemin="0" aria-valuemax="100">
                        ${(feature.importance * 100).toFixed(2)}%
                    </div>
                </div>
            </td>
        </tr>
    `).join('');
}

// Initialize variable selector
function initVariableSelector() {
    const selector = document.getElementById('variableSelector');
    if (!selector) return;

    selector.innerHTML = modelData.featureImportance.map(feature =>
        `<option value="${feature.name}">${feature.label}</option>`
    ).join('');

    // Add change event listener
    selector.addEventListener('change', function() {
        const selectedVariable = this.value;
        updateVariableInfo(selectedVariable);
        createVariableImpactChart(selectedVariable);
    });

    // Initialize with first variable
    if (modelData.featureImportance.length > 0) {
        const firstVariable = modelData.featureImportance[0].name;
        updateVariableInfo(firstVariable);
        createVariableImpactChart(firstVariable);
    }
}

// Update variable info panel
function updateVariableInfo(variableName) {
    const infoPanel = document.getElementById('variableInfo');
    if (!infoPanel) return;

    const feature = modelData.featureImportance.find(f => f.name === variableName);
    const description = modelData.variableDescriptions[variableName];

    if (!feature || !description) return;

    infoPanel.innerHTML = `
        <h6 class="text-primary mb-3">${feature.label}</h6>
        <p class="small mb-2"><strong>Descripción:</strong> ${description.description}</p>
        <p class="small mb-2">
            <strong>Importancia:</strong> 
            <span class="badge bg-${description.impact === 'Muy Alto' ? 'danger' : 
                                     description.impact === 'Alto' ? 'warning' : 
                                     description.impact === 'Medio' ? 'primary' : 'secondary'}">
                ${description.importance}
            </span>
        </p>
        <p class="small mb-2"><strong>Impacto:</strong> ${description.impact}</p>
        <div class="alert alert-info small mb-0">
            <i class="bi bi-lightbulb"></i> ${description.recommendation}
        </div>
    `;
}

// Responsive chart resize
window.addEventListener('resize', function() {
    Object.values(chartInstances).forEach(chart => {
        if (chart) chart.resize();
    });
});

