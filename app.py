from flask import Flask, render_template, request, jsonify

from models import (
    get_filtros_disponibles,
    get_kpis,
    get_olap_data,
    get_detalle_data,
)

app = Flask(__name__)


# ─────────────────────────────────────────────
#  HOME
# ─────────────────────────────────────────────
@app.route('/')
def index():

    categories, regions, segments, ship_modes = get_filtros_disponibles()

    kpis = get_kpis()

    return render_template(
        'index.html',
        categories=categories,
        regions=regions,
        segments=segments,
        ship_modes=ship_modes,
        kpis=kpis
    )


# ─────────────────────────────────────────────
#  API OLAP
# ─────────────────────────────────────────────
@app.route('/api/olap')
def api_olap():

    category  = request.args.get('category')
    region    = request.args.get('region')
    segment   = request.args.get('segment')
    ship_mode = request.args.get('ship_mode')

    rows = get_olap_data(
        category,
        region,
        segment,
        ship_mode
    )

    # ─────────────────────────────────────────
    # Ventas por categoría
    # ─────────────────────────────────────────
    por_categoria = {}

    for r in rows:

        k = r.category or 'N/A'

        por_categoria[k] = (
            por_categoria.get(k, 0)
            + (r.total_sales or 0)
        )

    # ─────────────────────────────────────────
    # Ventas por región
    # ─────────────────────────────────────────
    por_region = {}

    for r in rows:

        k = r.region or 'N/A'

        por_region[k] = (
            por_region.get(k, 0)
            + (r.total_sales or 0)
        )

    # ─────────────────────────────────────────
    # Profit por segmento
    # ─────────────────────────────────────────
    por_segment = {}

    for r in rows:

        k = r.segment or 'N/A'

        por_segment[k] = (
            por_segment.get(k, 0)
            + (r.total_profit or 0)
        )

    # ─────────────────────────────────────────
    # Sales por Ship Mode
    # ─────────────────────────────────────────
    por_ship = {}

    for r in rows:

        k = r.ship_mode or 'N/A'

        por_ship[k] = (
            por_ship.get(k, 0)
            + (r.total_sales or 0)
        )

    # ─────────────────────────────────────────
    # Top subcategorías
    # ─────────────────────────────────────────
    por_subcategoria = {}

    for r in rows:

        k = r.sub_category or 'N/A'

        por_subcategoria[k] = (
            por_subcategoria.get(k, 0)
            + (r.total_sales or 0)
        )

    top_sub = dict(
        sorted(
            por_subcategoria.items(),
            key=lambda x: x[1],
            reverse=True
        )[:10]
    )

    return jsonify({

        'por_categoria': {
            'labels': list(por_categoria.keys()),
            'data': [round(v, 2) for v in por_categoria.values()]
        },

        'por_region': {
            'labels': list(por_region.keys()),
            'data': [round(v, 2) for v in por_region.values()]
        },

        'por_segment': {
            'labels': list(por_segment.keys()),
            'data': [round(v, 2) for v in por_segment.values()]
        },

        'por_ship_mode': {
            'labels': list(por_ship.keys()),
            'data': [round(v, 2) for v in por_ship.values()]
        },

        'top_subcategorias': {
            'labels': list(top_sub.keys()),
            'data': [round(v, 2) for v in top_sub.values()]
        }

    })


# ─────────────────────────────────────────────
#  API DETALLE
# ─────────────────────────────────────────────
@app.route('/api/detalle')
def api_detalle():

    category  = request.args.get('category')
    region    = request.args.get('region')
    segment   = request.args.get('segment')
    ship_mode = request.args.get('ship_mode')

    rows = get_detalle_data(
        category,
        region,
        segment,
        ship_mode
    )

    data = []

    for r in rows:

        data.append({

            'order_id': r.order_id,
            'customer_name': r.customer_name,
            'segment': r.segment,
            'region': r.region,
            'category': r.category,
            'sub_category': r.sub_category,
            'product_name': r.product_name,
            'sales': round(r.sales or 0, 2),
            'profit': round(r.profit or 0, 2),
            'quantity': r.quantity,
            'ship_mode': r.ship_mode

        })

    return jsonify(data)


# ─────────────────────────────────────────────
#  RUN
# ─────────────────────────────────────────────
if __name__ == '__main__':

    app.run(
        debug=True
    )