/* ══════════════════════════════════════════════
   PROFITVISION — script.js
══════════════════════════════════════════════ */

'use strict';

// ─────────────────────────────────────────────
// Paleta de colores
// ─────────────────────────────────────────────
const PALETTE = [
    '#6366f1',
    '#8b5cf6',
    '#ec4899',
    '#14b8a6',
    '#f59e0b',
    '#ef4444',
    '#06b6d4',
    '#84cc16'
];

// ─────────────────────────────────────────────
// Configuración global Chart.js
// ─────────────────────────────────────────────
Chart.defaults.color = '#94a3b8';

Chart.defaults.borderColor = '#1e293b';

Chart.defaults.font.family = "'Inter', sans-serif";

Chart.defaults.font.size = 12;


// ─────────────────────────────────────────────
// Variables globales
// ─────────────────────────────────────────────
let charts = {};

let tabla = null;


// ─────────────────────────────────────────────
// Obtener filtros
// ─────────────────────────────────────────────
function getFilters() {

    return {

        category: document.getElementById('f-category').value,

        subcategory: document.getElementById('f-subcategory').value,

        region: document.getElementById('f-region').value

    };

}


// ─────────────────────────────────────────────
// QueryString
// ─────────────────────────────────────────────
function buildQueryString(params) {

    return Object.entries(params)

        .filter(([, v]) => v)

        .map(([k, v]) =>

            `${encodeURIComponent(k)}=${encodeURIComponent(v)}`

        )

        .join('&');

}


// ─────────────────────────────────────────────
// Loading
// ─────────────────────────────────────────────
function showLoading(show) {

    const overlay = document.querySelector('.loading-overlay');

    if (!overlay) return;

    overlay.classList.toggle('active', show);

}


// ─────────────────────────────────────────────
// Destruir gráfico
// ─────────────────────────────────────────────
function destroyChart(id) {

    if (charts[id]) {

        charts[id].destroy();

        delete charts[id];

    }

}


// ─────────────────────────────────────────────
// Gráfico barras
// ─────────────────────────────────────────────
function makeBarChart(id, labels, data, label, color) {

    destroyChart(id);

    const ctx = document.getElementById(id).getContext('2d');

    charts[id] = new Chart(ctx, {

        type: 'bar',

        data: {

            labels,

            datasets: [{

                label,

                data,

                backgroundColor: color + 'bb',

                borderColor: color,

                borderWidth: 1,

                borderRadius: 6

            }]
        },

        options: {

            responsive: true,

            maintainAspectRatio: true,

            plugins: {

                legend: {

                    display: false

                }
            },

            scales: {

                x: {

                    grid: {

                        color: '#1e293b'

                    }
                },

                y: {

                    grid: {

                        color: '#1e293b'

                    }
                }
            }
        }
    });

}


// ─────────────────────────────────────────────
// Gráfico horizontal
// ─────────────────────────────────────────────
function makeHorizontalChart(id, labels, data, label) {

    destroyChart(id);

    const ctx = document.getElementById(id).getContext('2d');

    charts[id] = new Chart(ctx, {

        type: 'bar',

        data: {

            labels,

            datasets: [{

                label,

                data,

                backgroundColor: PALETTE.map(c => c + 'bb'),

                borderColor: PALETTE,

                borderWidth: 1

            }]
        },

        options: {

            indexAxis: 'y',

            responsive: true,

            plugins: {

                legend: {

                    display: false

                }
            },

            scales: {

                x: {

                    grid: {

                        color: '#1e293b'

                    }
                },

                y: {

                    grid: {

                        color: '#1e293b'

                    }
                }
            }
        }
    });

}


// ─────────────────────────────────────────────
// Gráfico donut
// ─────────────────────────────────────────────
function makeDonutChart(id, labels, data) {

    destroyChart(id);

    const ctx = document.getElementById(id).getContext('2d');

    charts[id] = new Chart(ctx, {

        type: 'doughnut',

        data: {

            labels,

            datasets: [{

                data,

                backgroundColor: PALETTE.map(c => c + 'cc'),

                borderWidth: 2,

                borderColor: '#0f172a'

            }]
        },

        options: {

            responsive: true,

            cutout: '60%',

            plugins: {

                legend: {

                    position: 'right'

                }
            }
        }
    });

}


// ─────────────────────────────────────────────
// Render gráficos
// ─────────────────────────────────────────────
function renderCharts(d) {

    // Ganancia por categoría
    makeBarChart(

        'chart-categorias',

        d.categorias.labels,

        d.categorias.data,

        'Ganancia',

        '#6366f1'

    );

    // Pérdidas por región
    makeDonutChart(

        'chart-regiones',

        d.regiones.labels,

        d.regiones.data

    );

    // Descuento por subcategoría
    makeHorizontalChart(

        'chart-subcategorias',

        d.subcategorias.labels,

        d.subcategorias.data,

        'Descuento'

    );

    // Productos con pérdida
    makeHorizontalChart(

        'chart-productos',

        d.productos.labels,

        d.productos.data,

        'Pérdidas'

    );

}


// ─────────────────────────────────────────────
// Render tabla
// ─────────────────────────────────────────────
function renderTabla(rows) {

    if (tabla) {

        tabla.destroy();

        tabla = null;

    }

    const tbody = document.getElementById('tabla-body');

    tbody.innerHTML = '';

    rows.forEach(r => {

        const tr = document.createElement('tr');

        tr.innerHTML = `

            <td>${r.product_name}</td>

            <td>${r.category}</td>

            <td>${r.subcategory}</td>

            <td>${r.region}</td>

            <td>${Number(r.sales).toFixed(2)}</td>

            <td>${Number(r.discount).toFixed(2)}</td>

            <td>${Number(r.profit).toFixed(2)}</td>

        `;

        tbody.appendChild(tr);

    });

    tabla = new DataTable('#tabla-detalle', {

        pageLength: 10,

        order: [[6, 'asc']],

        language: {

            search: 'Buscar:',

            lengthMenu: 'Mostrar _MENU_ registros',

            info: 'Mostrando _START_ a _END_ de _TOTAL_ registros',

            zeroRecords: 'Sin resultados',

            paginate: {

                first: 'Primero',

                last: 'Último',

                next: 'Siguiente',

                previous: 'Anterior'

            }
        }
    });

}


// ─────────────────────────────────────────────
// Cargar datos
// ─────────────────────────────────────────────
async function cargarDatos() {

    showLoading(true);

    const qs = buildQueryString(getFilters());

    try {

        // OLAP
        const resOlap = await fetch(`/api/olap?${qs}`);

        const olapData = await resOlap.json();

        renderCharts(olapData);

        // TABLA
        const resDetalle = await fetch(`/api/detalle?${qs}`);

        const detalleData = await resDetalle.json();

        renderTabla(detalleData);

    }

    catch (err) {

        console.error(err);

    }

    finally {

        showLoading(false);

    }

}


// ─────────────────────────────────────────────
// Eventos
// ─────────────────────────────────────────────
document

    .getElementById('btn-filtrar')

    .addEventListener('click', cargarDatos);


document

    .getElementById('btn-reset')

    .addEventListener('click', () => {

        [

            'f-category',

            'f-subcategory',

            'f-region'

        ].forEach(id => {

            document.getElementById(id).value = '';

        });

        cargarDatos();

    });


// ─────────────────────────────────────────────
// Inicializar
// ─────────────────────────────────────────────
window.addEventListener('load', cargarDatos);