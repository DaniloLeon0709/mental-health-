/* jshint esversion: 6 */
/* global module */
// Data from the trained Random Forest model
// Model results loaded from results_latest.json

"use strict";

const modelData = {
    // Model performance metrics
    metrics: {
        accuracy: 0.9805,
        precision: 0.9805,
        recall: 0.9805,
        f1Score: 0.9805,
        nSamplesTrain: 232040,
        nSamplesTest: 58011,
        nFeatures: 15
    },

    // Feature importance (sorted by importance)
    featureImportance: [
        { name: 'Occupation', importance: 0.1837, label: 'Ocupación' },
        { name: 'Days_Indoors', importance: 0.1788, label: 'Días en Interiores' },
        { name: 'Social_Weakness', importance: 0.1170, label: 'Debilidad Social' },
        { name: 'Growing_Stress', importance: 0.1152, label: 'Estrés Creciente' },
        { name: 'Work_Interest', importance: 0.1023, label: 'Interés en Trabajo' },
        { name: 'Mood_Swings', importance: 0.0978, label: 'Cambios de Humor' },
        { name: 'Changes_Habits', importance: 0.0943, label: 'Cambios de Hábitos' },
        { name: 'Coping_Struggles', importance: 0.0560, label: 'Dificultades de Afrontamiento' },
        { name: 'Gender', importance: 0.0436, label: 'Género' },
        { name: 'Country', importance: 0.0042, label: 'País' },
        { name: 'care_options', importance: 0.0020, label: 'Opciones de Cuidado' },
        { name: 'mental_health_interview', importance: 0.0015, label: 'Entrevista de Salud Mental' },
        { name: 'family_history', importance: 0.0014, label: 'Historia Familiar' },
        { name: 'treatment', importance: 0.0013, label: 'Tratamiento Previo' },
        { name: 'self_employed', importance: 0.0008, label: 'Auto-empleado' }
    ],

    // Classification report
    classificationReport: {
        '0': { // No
            precision: 0.9835,
            recall: 0.9847,
            f1Score: 0.9841,
            support: 18903
        },
        '1': { // Yes
            precision: 0.9836,
            recall: 0.9799,
            f1Score: 0.9817,
            support: 20663
        },
        '2': { // Maybe
            precision: 0.9740,
            recall: 0.9770,
            f1Score: 0.9755,
            support: 18445
        }
    },

    // Confusion matrix [Real x Predicted]
    confusionMatrix: [
        [18613, 119, 171],   // Real: No
        [106, 20247, 310],   // Real: Yes
        [207, 218, 18020]    // Real: Maybe
    ],

    // Target distribution
    targetDistribution: {
        labels: ['Yes', 'No', 'Maybe'],
        values: [103313, 94516, 92222],
        percentages: [35.6, 32.6, 31.8]
    },

    // Variable descriptions and recommendations
    variableDescriptions: {
        'Occupation': {
            description: 'Tipo de trabajo o ocupación actual',
            impact: 'Muy Alto',
            importance: '18.37%',
            recommendation: 'El ambiente laboral es el factor MÁS importante. Considera cambios si tu trabajo afecta tu bienestar.'
        },
        'Days_Indoors': {
            description: 'Cantidad de días que pasas en interiores sin salir',
            impact: 'Muy Alto',
            importance: '17.88%',
            recommendation: 'El aislamiento prolongado es crítico. Intenta salir al aire libre regularmente.'
        },
        'Social_Weakness': {
            description: 'Dificultades en relaciones sociales e interacción',
            impact: 'Alto',
            importance: '11.70%',
            recommendation: 'Fortalecer conexiones sociales es fundamental para la salud mental.'
        },
        'Growing_Stress': {
            description: 'Nivel de estrés que va en aumento',
            impact: 'Alto',
            importance: '11.52%',
            recommendation: 'El estrés creciente requiere atención inmediata. Considera técnicas de manejo de estrés.'
        },
        'Work_Interest': {
            description: 'Nivel de interés y motivación en el trabajo',
            impact: 'Alto',
            importance: '10.23%',
            recommendation: 'La falta de interés laboral afecta significativamente. Busca actividades que te motiven.'
        },
        'Mood_Swings': {
            description: 'Frecuencia e intensidad de cambios de humor',
            impact: 'Medio',
            importance: '9.78%',
            recommendation: 'Los cambios de humor frecuentes pueden indicar necesidad de apoyo profesional.'
        },
        'Changes_Habits': {
            description: 'Modificaciones recientes en rutinas y comportamientos',
            impact: 'Medio',
            importance: '9.43%',
            recommendation: 'Cambios drásticos de hábitos merecen atención y posible intervención.'
        },
        'Coping_Struggles': {
            description: 'Dificultades para manejar problemas y situaciones difíciles',
            impact: 'Medio',
            importance: '5.60%',
            recommendation: 'Aprender estrategias de afrontamiento efectivas es crucial.'
        },
        'Gender': {
            description: 'Género de la persona',
            impact: 'Bajo',
            importance: '4.36%',
            recommendation: 'Factor demográfico con influencia moderada.'
        },
        'Country': {
            description: 'País de residencia',
            impact: 'Muy Bajo',
            importance: '0.42%',
            recommendation: 'Factor geográfico con mínima influencia en el modelo.'
        }
    },

    // Recommendations based on risk factors
    recommendations: {
        high_risk: [
            {
                title: 'Buscar Apoyo Profesional Inmediato',
                description: 'Consulta con un profesional de salud mental lo antes posible.',
                icon: 'bi-hospital'
            },
            {
                title: 'Mejorar Ambiente Laboral',
                description: 'Evalúa cambios en tu trabajo o considera opciones de flexibilidad laboral.',
                icon: 'bi-building'
            },
            {
                title: 'Reducir Aislamiento',
                description: 'Sal al exterior diariamente, incluso si son paseos cortos.',
                icon: 'bi-sun'
            },
            {
                title: 'Fortalecer Red de Apoyo',
                description: 'Mantén contacto regular con amigos y familiares.',
                icon: 'bi-people'
            },
            {
                title: 'Técnicas de Manejo de Estrés',
                description: 'Practica meditación, yoga o ejercicios de respiración.',
                icon: 'bi-heart-pulse'
            }
        ],
        medium_risk: [
            {
                title: 'Monitorear Síntomas',
                description: 'Mantén registro de tus emociones y busca patrones.',
                icon: 'bi-journal-text'
            },
            {
                title: 'Actividad Física Regular',
                description: 'El ejercicio mejora significativamente el estado de ánimo.',
                icon: 'bi-bicycle'
            },
            {
                title: 'Rutina de Sueño Saludable',
                description: 'Establece horarios consistentes para dormir.',
                icon: 'bi-moon-stars'
            },
            {
                title: 'Actividades Sociales',
                description: 'Participa en grupos o actividades que disfrutes.',
                icon: 'bi-people-fill'
            },
            {
                title: 'Hobbies y Pasatiempos',
                description: 'Dedica tiempo a actividades que te generen satisfacción.',
                icon: 'bi-palette'
            }
        ],
        low_risk: [
            {
                title: 'Mantener Hábitos Saludables',
                description: 'Continúa con tus rutinas positivas actuales.',
                icon: 'bi-check-circle'
            },
            {
                title: 'Prevención Proactiva',
                description: 'Mantén equilibrio entre trabajo y vida personal.',
                icon: 'bi-balance-scale'
            },
            {
                title: 'Red de Apoyo',
                description: 'Cultiva y mantén relaciones sociales saludables.',
                icon: 'bi-chat-heart'
            },
            {
                title: 'Autocuidado Regular',
                description: 'Dedica tiempo a actividades que disfrutas.',
                icon: 'bi-heart'
            }
        ]
    },

    // Class labels
    classLabels: {
        0: { name: 'No', description: 'Sin problemas de salud mental', color: '#198754' },
        1: { name: 'Yes', description: 'Con problemas de salud mental', color: '#dc3545' },
        2: { name: 'Maybe', description: 'Posibles problemas de salud mental', color: '#ffc107' }
    }
};

// Helper function to get feature importance by name
function getFeatureImportance(featureName) {
    const feature = modelData.featureImportance.find(f => f.name === featureName);
    return feature ? feature.importance : 0;
}

// Helper function to get top N features
function getTopFeatures(n = 10) {
    return modelData.featureImportance.slice(0, n);
}

// Helper function to categorize risk level
function getRiskLevel(prediction, confidence) {
    if (prediction === 1 && confidence > 0.8) {
        return { level: 'Alto', class: 'danger', recommendations: modelData.recommendations.high_risk };
    } else if (prediction === 2 || (prediction === 1 && confidence <= 0.8)) {
        return { level: 'Medio', class: 'warning', recommendations: modelData.recommendations.medium_risk };
    } else {
        return { level: 'Bajo', class: 'success', recommendations: modelData.recommendations.low_risk };
    }
}

// Simulate prediction (in real app, this would call the backend/model)
function simulatePrediction(formData) {
    // Simple heuristic based on high-importance variables
    let score = 0;

    // High importance factors
    if (formData.occupation >= 3) score += 3;
    if (formData.days_indoors >= 3) score += 3;
    if (formData.social_weakness >= 1) score += 2;
    if (formData.growing_stress >= 1) score += 2;
    if (formData.work_interest <= 0) score += 2;
    if (formData.mood_swings >= 2) score += 2;
    if (formData.changes_habits >= 1) score += 1;
    if (formData.coping_struggles >= 1) score += 1;

    // Determine prediction based on score
    let prediction, probabilities;

    if (score >= 10) {
        prediction = 1; // Yes
        probabilities = [0.05, 0.85, 0.10];
    } else if (score >= 6) {
        prediction = 2; // Maybe
        probabilities = [0.15, 0.25, 0.60];
    } else if (score >= 3) {
        prediction = 2; // Maybe
        probabilities = [0.40, 0.15, 0.45];
    } else {
        prediction = 0; // No
        probabilities = [0.90, 0.05, 0.05];
    }

    return {
        prediction: prediction,
        probabilities: probabilities,
        confidence: Math.max(...probabilities)
    };
}

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { modelData, getFeatureImportance, getTopFeatures, getRiskLevel, simulatePrediction };
}

