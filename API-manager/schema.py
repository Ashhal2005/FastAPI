from pydantic import BaseModel, EmailStr, Field, computed_field, field_validator
from typing import Annotated, Literal, Optional
from uuid import UUID, uuid4
from datetime import datetime, timedelta
from secrets import token_urlsafe


class APIkey(BaseModel):
    id : UUID = Field(default_factory= uuid4)
    developer_name : Annotated[str, Field(...,min_length=3 ,max_length=50, description="This API is assigned to this developer")]
    email : Annotated[EmailStr, Field(..., description="Email of the developer")]
    api_key : str = Field(default_factory= lambda : token_urlsafe(30))
    tier :  Annotated[Literal["Free", "Pro", "Premium"],Field(...,description="Tier of Developer API key")]
    created_at : datetime = Field(default_factory=datetime.now)
    is_active : Annotated[bool, Field(True, description="Activity of Api key")]

    @computed_field
    @property
    def expiry_date(self) -> datetime:
        return self.created_at + timedelta(days=30)

    @computed_field
    @property
    def daily_limit(self) -> int:
        if self.tier == "Free":
            return 20
        elif self.tier == "Pro":
            return 100
        else:
            return 200

class APIUpdate(BaseModel):
    developer_name : Annotated[Optional[str], Field(default=None)]
    email : Annotated[Optional[EmailStr], Field(default=None)]
    tier :  Annotated[Optional[Literal["Free", "Pro", "Premium"]],Field(default=None)]
    is_active : Annotated[Optional[bool], Field(default=None)]

class APIcreate(BaseModel):
    developer_name : Annotated[str, Field(...,min_length=3 ,max_length=50, description="Enter your Full name")]
    email : Annotated[EmailStr, Field(..., description="Enter your Company Email")]
    tier :  Annotated[Literal["Free", "Pro", "Premium"],Field(...,description="API key tier")]
