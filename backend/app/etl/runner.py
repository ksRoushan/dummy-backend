
from app.database import SessionLocal
from app.models.redshift_query_registry import RedshiftQueryRegistry
from app.etl.extract import extract_redshift
from app.etl.transform import normalize
from app.etl.load import load
def run_etl():
    db = SessionLocal()
    q = db.query(RedshiftQueryRegistry).filter_by(query_name="pab_base_data", is_active=True).one()
    db.close()
    rows = extract_redshift(q.query_sql)
    load(normalize(rows))
