/* jshint esversion: 6 */
/* global bootstrap, chartInstances, initializeCharts, console, alert */
// Main.js - Main application logic and navigation
// ES6 Syntax

"use strict";

// Initialize application when DOM is ready
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

// Initialize application
function initializeApp() {
    console.log('Mental Health Predictor App initialized');

    // Initialize navigation
    initializeNavigation();

    // Initialize charts
    initializeCharts();

    // Add scroll animations
    initializeScrollAnimations();

    // Load initial section (home)
    showSection('home');
}

// Navigation
function initializeNavigation() {
    const navLinks = document.querySelectorAll('.nav-link[data-section]');

    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();

            const sectionId = this.getAttribute('data-section');
            showSection(sectionId);

            // Update active nav link
            navLinks.forEach(l => l.classList.remove('active'));
            this.classList.add('active');

            // Collapse mobile menu if open
            const navbarCollapse = document.getElementById('navbarNav');
            if (navbarCollapse.classList.contains('show')) {
                const bsCollapse = new bootstrap.Collapse(navbarCollapse);
                bsCollapse.hide();
            }
        });
    });
}

// Show section
function showSection(sectionId) {
    // Hide all sections
    const sections = document.querySelectorAll('.section-content');
    sections.forEach(section => {
        section.classList.remove('active');
    });

    // Show selected section
    const targetSection = document.getElementById(sectionId);
    if (targetSection) {
        targetSection.classList.add('active');

        // Scroll to top smoothly
        window.scrollTo({ top: 0, behavior: 'smooth' });

        // Re-render charts if in analytics section
        if (sectionId === 'analytics') {
            setTimeout(() => {
                Object.values(chartInstances).forEach(chart => {
                    if (chart) {
                        chart.resize();
                    }
                });
            }, 100);
        }
    }
}

// Navigate to section programmatically
function navigateToSection(sectionId) {
    const navLink = document.querySelector(`.nav-link[data-section="${sectionId}"]`);
    if (navLink) {
        navLink.click();
    }
}

// Scroll animations
function initializeScrollAnimations() {
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    // Observe cards
    const cards = document.querySelectorAll('.card, .feature-card');
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'all 0.6s ease-out';
        observer.observe(card);
    });
}

// Update metrics display (animated counter)
function animateValue(element, start, end, duration) {
    if (!element) {
        return;
    }

    const range = end - start;
    const increment = range / (duration / 16);
    let current = start;

    const timer = setInterval(function() {
        current += increment;
        if ((increment > 0 && current >= end) || (increment < 0 && current <= end)) {
            element.textContent = end.toFixed(2) + '%';
            clearInterval(timer);
        } else {
            element.textContent = current.toFixed(2) + '%';
        }
    }, 16);
}

// Handle responsive behavior
let resizeTimer;
window.addEventListener('resize', function() {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function() {
        // Resize charts
        Object.values(chartInstances).forEach(chart => {
            if (chart) {
                chart.resize();
            }
        });
    }, 250);
});

// Keyboard navigation
document.addEventListener('keydown', function(e) {
    // Press 'h' for home
    if (e.key === 'h' && !e.ctrlKey && !e.altKey) {
        const activeElement = document.activeElement;
        if (activeElement.tagName !== 'INPUT' && activeElement.tagName !== 'SELECT') {
            navigateToSection('home');
        }
    }

    // Press 'p' for predictor
    if (e.key === 'p' && !e.ctrlKey && !e.altKey) {
        const activeElement = document.activeElement;
        if (activeElement.tagName !== 'INPUT' && activeElement.tagName !== 'SELECT') {
            navigateToSection('predictor');
        }
    }

    // Press 'a' for analytics
    if (e.key === 'a' && !e.ctrlKey && !e.altKey) {
        const activeElement = document.activeElement;
        if (activeElement.tagName !== 'INPUT' && activeElement.tagName !== 'SELECT') {
            navigateToSection('analytics');
        }
    }

    // Press 'i' for insights
    if (e.key === 'i' && !e.ctrlKey && !e.altKey) {
        const activeElement = document.activeElement;
        if (activeElement.tagName !== 'INPUT' && activeElement.tagName !== 'SELECT') {
            navigateToSection('insights');
        }
    }
});

// Initialize Bootstrap tooltips
const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
[...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl));

// Initialize Bootstrap popovers
const popoverTriggerList = document.querySelectorAll('[data-bs-toggle="popover"]');
[...popoverTriggerList].map(popoverTriggerEl => new bootstrap.Popover(popoverTriggerEl));

// Add loading overlay
function showLoadingOverlay(message = 'Cargando...') {
    const overlay = document.createElement('div');
    overlay.id = 'loadingOverlay';
    overlay.className = 'position-fixed top-0 start-0 w-100 h-100 d-flex align-items-center justify-content-center';
    overlay.style.backgroundColor = 'rgba(0,0,0,0.5)';
    overlay.style.zIndex = '9999';
    overlay.innerHTML = `
        <div class="text-center">
            <div class="spinner-border text-light mb-3" style="width: 3rem; height: 3rem;" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="text-white">${message}</p>
        </div>
    `;
    document.body.appendChild(overlay);
}

function hideLoadingOverlay() {
    const overlay = document.getElementById('loadingOverlay');
    if (overlay) {
        overlay.remove();
    }
}

// Print functionality
function printResults() {
    window.print();
}

// Export results as PDF (would require additional library like jsPDF)
function exportResultsPDF() {
    alert('Funcionalidad de exportación a PDF en desarrollo');
}

// Share results
function shareResults() {
    if (navigator.share) {
        navigator.share({
            title: 'Mental Health Assessment Results',
            text: 'He completado mi evaluación de salud mental',
            url: window.location.href
        }).catch(err => console.log('Error sharing:', err));
    } else {
        // Fallback: copy to clipboard
        navigator.clipboard.writeText(window.location.href)
            .then(() => alert('Link copiado al portapapeles'))
            .catch(err => console.log('Error copying:', err));
    }
}

// Handle browser back/forward
window.addEventListener('popstate', function(e) {
    if (e.state && e.state.section) {
        showSection(e.state.section);
    }
});

// Track page views (for analytics)
function trackPageView(sectionId) {
    // This would integrate with Google Analytics or similar
    console.log(`Page view: ${sectionId}`);
}

// Error handling
window.addEventListener('error', function(e) {
    console.error('Global error:', e.error);
    // Show user-friendly error message
    // In production, this would report to error tracking service
});

// Service Worker registration (for PWA)
// Uncomment when service worker is implemented
/*
if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/sw.js')
        .then(reg => console.log('Service Worker registered'))
        .catch(err => console.log('Service Worker registration failed'));
}
*/

// Add dark mode toggle (optional)
function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    localStorage.setItem('darkMode', document.body.classList.contains('dark-mode'));
}

// Load dark mode preference
if (localStorage.getItem('darkMode') === 'true') {
    document.body.classList.add('dark-mode');
}

// Console welcome message
console.log('%c Mental Health Predictor ', 'background: #0d6efd; color: white; font-size: 16px; padding: 10px;');
console.log('%c Powered by Random Forest ML Model ', 'background: #198754; color: white; font-size: 12px; padding: 5px;');
console.log('%c Accuracy: 98.05% ', 'background: #ffc107; color: black; font-size: 12px; padding: 5px;');

// Expose global functions
window.navigateToSection = navigateToSection;
window.showLoadingOverlay = showLoadingOverlay;
window.hideLoadingOverlay = hideLoadingOverlay;
window.printResults = printResults;
window.exportResultsPDF = exportResultsPDF;
window.shareResults = shareResults;
window.toggleDarkMode = toggleDarkMode;

