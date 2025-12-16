
from pydantic import BaseModel
class DashboardRow(BaseModel):
    country_id:int; product_id:int; month:str
