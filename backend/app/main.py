from fastapi import FastAPI
from app.core.config import settings
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes_auth, routes_cards, routes_excel

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Set all CORS enabled origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Welcome to Visiting Card Extractor API"}

app.include_router(routes_auth.router, prefix=settings.API_V1_STR + "/auth", tags=["auth"])
app.include_router(routes_cards.router, prefix=settings.API_V1_STR + "/cards", tags=["cards"])
app.include_router(routes_excel.router, prefix=settings.API_V1_STR + "/excel", tags=["excel"])