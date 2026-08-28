from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fetcher import get_headlines
from satirist import satirize

app = FastAPI(title="Satirical News API")

@app.get("/headlines")
def headlines(category: str = "technology", country: str = "us", page_size: int = 5):
    try:
        return get_headlines(category=category, country=country, page_size=page_size)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class SatirizeRequest(BaseModel):
    title: str
    description: str
    style: str = "deadpan"

@app.post("/satirize")
def satirize_article(request: SatirizeRequest):
    try:
        result = satirize(request.title, request.description, request.style)
        return {"satirical_version": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def root():
    return {"message": "Satirical News API is running. Visit /docs for interactive documentation."}