/* ==========================================================================
   SecureScan - Chart.js Visualizations & Dashboard Graphs
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    // Configure Global Chart Defaults for Dark Theme
    if (typeof Chart !== 'undefined') {
        Chart.defaults.color = '#94A3B8';
        Chart.defaults.font.family = "'Inter', sans-serif";
        Chart.defaults.plugins.legend.labels.usePointStyle = true;
        Chart.defaults.plugins.legend.labels.padding = 15;
        
        initDashboardCharts();
        initAnalyticsCharts();
    }
});

function initDashboardCharts() {
    // 1. Risk Distribution (Pie Chart)
    const riskCtx = document.getElementById('riskDistributionChart')?.getContext('2d');
    if (riskCtx) {
        new Chart(riskCtx, {
            type: 'doughnut',
            data: {
                labels: ['Informational', 'Low', 'Medium', 'High'],
                datasets: [{
                    data: [4, 0, 0, 0],
                    backgroundColor: ['#00E5FF', '#22C55E', '#F59E0B', '#EF4444'],
                    borderColor: '#111827',
                    borderWidth: 3,
                    hoverOffset: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { position: 'bottom' },
                    tooltip: {
                        callbacks: {
                            label: function(context) {
                                return ` ${context.label}: ${context.raw} Finding(s)`;
                            }
                        }
                    }
                },
                cutout: '70%'
            }
        });
    }

    // 2. Assessment Progress (Bar Chart)
    const progressCtx = document.getElementById('assessmentProgressChart')?.getContext('2d');
    if (progressCtx) {
        new Chart(progressCtx, {
            type: 'bar',
            data: {
                labels: ['Recon', 'Nmap', 'DevTools', 'ZAP Scan', 'Evidence', 'Report'],
                datasets: [{
                    label: 'Completion %',
                    data: [100, 100, 100, 100, 100, 100],
                    backgroundColor: 'rgba(0, 229, 255, 0.7)',
                    borderColor: '#00E5FF',
                    borderWidth: 1.5,
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100,
                        grid: { color: 'rgba(255, 255, 255, 0.05)' }
                    },
                    x: {
                        grid: { display: false }
                    }
                },
                plugins: {
                    legend: { display: false }
                }
            }
        });
    }

    // 3. Workflow Timeline (Line Chart)
    const timelineCtx = document.getElementById('workflowTimelineChart')?.getContext('2d');
    if (timelineCtx) {
        new Chart(timelineCtx, {
            type: 'line',
            data: {
                labels: ['Stage 1', 'Stage 2', 'Stage 3', 'Stage 4', 'Stage 5', 'Stage 6', 'Stage 7', 'Stage 8'],
                datasets: [{
                    label: 'Workflow Milestones Executed',
                    data: [10, 25, 40, 55, 70, 85, 95, 100],
                    borderColor: '#2962FF',
                    backgroundColor: 'rgba(41, 98, 255, 0.15)',
                    fill: true,
                    tension: 0.4,
                    pointBackgroundColor: '#00E5FF',
                    pointBorderColor: '#00E5FF',
                    pointRadius: 5
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 100,
                        grid: { color: 'rgba(255, 255, 255, 0.05)' }
                    },
                    x: {
                        grid: { color: 'rgba(255, 255, 255, 0.05)' }
                    }
                },
                plugins: {
                    legend: { display: false }
                }
            }
        });
    }

    // 4. Assessment Completion Gauge (Doughnut)
    const completionCtx = document.getElementById('completionGaugeChart')?.getContext('2d');
    if (completionCtx) {
        new Chart(completionCtx, {
            type: 'doughnut',
            data: {
                labels: ['Completed', 'Remaining'],
                datasets: [{
                    data: [100, 0],
                    backgroundColor: ['#00E5FF', 'rgba(255, 255, 255, 0.1)'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: '80%',
                plugins: {
                    legend: { display: false },
                    tooltip: { enabled: false }
                }
            }
        });
    }
}

function initAnalyticsCharts() {
    // 5. Assessment Results (Pie Chart)
    const resultsCtx = document.getElementById('assessmentResultsChart')?.getContext('2d');
    if (resultsCtx) {
        new Chart(resultsCtx, {
            type: 'pie',
            data: {
                labels: ['Host Unreachable', 'Connection Timeout', 'Headers Blocked', 'ZAP Interrupted'],
                datasets: [{
                    data: [25, 25, 25, 25],
                    backgroundColor: ['#00E5FF', '#2962FF', '#F59E0B', '#EF4444'],
                    borderColor: '#111827',
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { position: 'right' }
                }
            }
        });
    }

    // 6. Tools Used (Bar Chart)
    const toolsCtx = document.getElementById('toolsUsedChart')?.getContext('2d');
    if (toolsCtx) {
        new Chart(toolsCtx, {
            type: 'bar',
            data: {
                labels: ['Nmap', 'Chrome DevTools', 'OWASP ZAP'],
                datasets: [{
                    label: 'Assessment Workload Share (%)',
                    data: [35, 40, 25],
                    backgroundColor: ['rgba(0, 229, 255, 0.75)', 'rgba(41, 98, 255, 0.75)', 'rgba(34, 197, 94, 0.75)'],
                    borderColor: ['#00E5FF', '#2962FF', '#22C55E'],
                    borderWidth: 1.5,
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    y: {
                        beginAtZero: true,
                        max: 50,
                        grid: { color: 'rgba(255, 255, 255, 0.05)' }
                    },
                    x: { grid: { display: false } }
                },
                plugins: {
                    legend: { display: false }
                }
            }
        });
    }
}
