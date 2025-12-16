
from app.database import engine
from app.models.base import Base
import app.models.redshift_query_registry, app.models.dim_country, app.models.dim_product, app.models.fact_pab_monthly, app.models.config_target_coverage
Base.metadata.create_all(bind=engine)
