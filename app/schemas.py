from pydantic import BaseModel, HttpUrl


class URLCreate(BaseModel):
    long_url: HttpUrl


class URLResponse(BaseModel):
    original_url: str
    short_code: str
    short_url: str