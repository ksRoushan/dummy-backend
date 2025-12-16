
from dotenv import load_dotenv
import os
load_dotenv()
class Settings:
    POSTGRES_URL = (
        f"postgresql+psycopg2://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@"
        f"{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_DB')}"
    )
    REDSHIFT = dict(
        host=os.getenv("REDSHIFT_HOST"), port=os.getenv("REDSHIFT_PORT"),
        dbname=os.getenv("REDSHIFT_DB"), user=os.getenv("REDSHIFT_USER"),
        password=os.getenv("REDSHIFT_PASSWORD")
    )
settings = Settings()
