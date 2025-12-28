
from datetime import datetime
from typing import Optional
from pydantic import BaseModel
import uuid
from enum import Enum


class Vip_type(Enum):
    WEREAD = 1


class VipBase(BaseModel):
    type: int = Vip_type.WEREAD.value
    start_time: datetime = None 
    end_time: datetime = None
    vip_id: int = -1
    notion_token: Optional[str] = ""
    weread_cookie: Optional[str] = ""
    notion_page: Optional[str] = ""
    cc_id: Optional[str] =""
    cc_password: Optional[str] = ""
    product_name: Optional[str] = ""
    register_time: datetime = None
    vip_price: float = 0

class VipManager(VipBase):
    vip_id: int = None
    product_name: str = None
    register_time: datetime = None
    vip_price: float = None
    notion_token: str = None
    weread_cookie: str = None
    notion_page: str = None
    cc_id: str = None
    cc_password: str = None
    type: int = 1
    start_time: datetime = None
    end_time: datetime = None

class VipSchema(VipBase):

    class Config:
        from_attributes = True