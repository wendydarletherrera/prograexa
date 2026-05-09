from sqlalchemy import Column, Integer, String, Float, Date
from config import Base, Session


# ═════════════════════════════════════
# VISTA OLAP PRINCIPAL
# ═════════════════════════════════════
class VwOlapSuperstore(Base):

    __tablename__ = 'vw_olap_superstore'
    __table_args__ = {'schema': 'superstore'}

    id = Column(Integer, primary_key=True)

    category = Column(String)
    sub_category = Column(String)
    region = Column(String)
    segment = Column(String)
    ship_mode = Column(String)

    total_ordenes = Column(Integer)

    total_ventas = Column(Float)
    total_ganancia = Column(Float)
    total_cantidad = Column(Float)

    promedio_descuento = Column(Float)

    venta_maxima = Column(Float)
    venta_minima = Column(Float)

    ranking_ventas = Column(Integer)


# ═════════════════════════════════════
# VISTA DETALLE
# ═════════════════════════════════════
class VwDetalleSuperstore(Base):

    __tablename__ = 'vw_detalle_superstore'
    __table_args__ = {'schema': 'superstore'}

    order_id = Column(String, primary_key=True)

    order_date = Column(Date)
    ship_date = Column(Date)

    ship_mode = Column(String)

    customer_id = Column(String)
    customer_name = Column(String)

    segment = Column(String)

    country = Column(String)
    city = Column(String)
    state = Column(String)
    region = Column(String)

    product_id = Column(String)

    category = Column(String)
    sub_category = Column(String)

    product_name = Column(String)

    sales = Column(Float)
    quantity = Column(Float)
    discount = Column(Float)
    profit = Column(Float)


# ═════════════════════════════════════
# KPIs
# ═════════════════════════════════════
class VwKpisSuperstore(Base):

    __tablename__ = 'vw_kpis_superstore'
    __table_args__ = {'schema': 'superstore'}

    total_ordenes = Column(Integer, primary_key=True)

    ventas_totales = Column(Float)
    ganancias_totales = Column(Float)

    promedio_descuento = Column(Float)

    categoria_top = Column(String)
    region_top = Column(String)


# ═════════════════════════════════════
# FILTROS
# ═════════════════════════════════════
def get_filtros_disponibles():

    session = Session()

    try:

        categories = [
            r[0]
            for r in session.query(
                VwOlapSuperstore.category
            ).distinct().order_by(
                VwOlapSuperstore.category
            ).all()
            if r[0]
        ]

        subcategories = [
            r[0]
            for r in session.query(
                VwOlapSuperstore.sub_category
            ).distinct().order_by(
                VwOlapSuperstore.sub_category
            ).all()
            if r[0]
        ]

        regions = [
            r[0]
            for r in session.query(
                VwOlapSuperstore.region
            ).distinct().order_by(
                VwOlapSuperstore.region
            ).all()
            if r[0]
        ]

        segments = [
            r[0]
            for r in session.query(
                VwOlapSuperstore.segment
            ).distinct().order_by(
                VwOlapSuperstore.segment
            ).all()
            if r[0]
        ]

        return categories, subcategories, regions, segments

    finally:
        session.close()


# ═════════════════════════════════════
# KPIs
# ═════════════════════════════════════
def get_kpis():

    session = Session()

    try:
        return session.query(VwKpisSuperstore).first()

    finally:
        session.close()


# ═════════════════════════════════════
# DATOS OLAP
# ═════════════════════════════════════
def get_olap_data(
    category=None,
    sub_category=None,
    region=None,
    segment=None
):

    session = Session()

    try:

        q = session.query(VwOlapSuperstore)

        if category:
            q = q.filter(
                VwOlapSuperstore.category == category
            )

        if sub_category:
            q = q.filter(
                VwOlapSuperstore.sub_category == sub_category
            )

        if region:
            q = q.filter(
                VwOlapSuperstore.region == region
            )

        if segment:
            q = q.filter(
                VwOlapSuperstore.segment == segment
            )

        return q.order_by(
            VwOlapSuperstore.total_ventas.desc()
        ).all()

    finally:
        session.close()


# ═════════════════════════════════════
# DATOS DETALLE
# ═════════════════════════════════════
def get_detalle_data(
    category=None,
    sub_category=None,
    region=None,
    segment=None
):

    session = Session()

    try:

        q = session.query(VwDetalleSuperstore)

        if category:
            q = q.filter(
                VwDetalleSuperstore.category == category
            )

        if sub_category:
            q = q.filter(
                VwDetalleSuperstore.sub_category == sub_category
            )

        if region:
            q = q.filter(
                VwDetalleSuperstore.region == region
            )

        if segment:
            q = q.filter(
                VwDetalleSuperstore.segment == segment
            )

        return q.order_by(
            VwDetalleSuperstore.sales.desc()
        ).limit(500).all()

    finally:
        session.close()