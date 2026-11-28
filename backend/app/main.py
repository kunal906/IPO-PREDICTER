from decimal import Decimal
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

from .providers.manual import ConfiguredIPOProvider


UNAVAILABLE = "Data unavailable — source could not be verified."
app = FastAPI(title="IPO Insight API", version="1.0.0", docs_url="/swagger")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Accept", "Content-Type"],
)


class CalculatorRequest(BaseModel):
    budget: Decimal = Field(gt=0)
    lot_size: int = Field(gt=0)
    ipo_price: Decimal = Field(gt=0)
    estimated_profit_per_lot: Decimal | None = None


class CalculatorResponse(BaseModel):
    maximum_lots: int
    capital_required: Decimal
    estimated_profit: Decimal | None
    disclaimer: str


class DataPoint(BaseModel):
    value: Decimal | None
    source: str | None
    timestamp: str | None
    freshness: Literal["LIVE", "STALE", "MANUAL", "UNAVAILABLE", "CONFLICTED"]
    message: str | None = None


@app.get("/api/v1/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/calculator", response_model=CalculatorResponse)
def calculator(request: CalculatorRequest) -> CalculatorResponse:
    investment_per_lot = request.ipo_price * request.lot_size
    maximum_lots = int(request.budget // investment_per_lot)
    capital_required = maximum_lots * investment_per_lot
    estimated_profit = (
        maximum_lots * request.estimated_profit_per_lot
        if request.estimated_profit_per_lot is not None
        else None
    )
    return CalculatorResponse(
        maximum_lots=maximum_lots,
        capital_required=capital_required,
        estimated_profit=estimated_profit,
        disclaimer="Estimate based on current market indicator, not a guaranteed outcome.",
    )


@app.get("/api/v1/ipos")
def ipos() -> JSONResponse:
    return JSONResponse({"data": [], "message": "Live data source not configured."})


def unavailable_collection(field: str) -> JSONResponse:
    return JSONResponse(
        content={"data": [], "message": UNAVAILABLE, "field": field}
    )


@app.get("/api/v1/ipos/live")
async def live_ipos() -> JSONResponse:
    records, message = await ConfiguredIPOProvider().fetch()
    if records:
        return JSONResponse({"data": records})
    return JSONResponse({"data": [], "message": message or UNAVAILABLE, "field": "ipos"})


@app.get("/api/v1/ipos/upcoming")
def upcoming_ipos() -> JSONResponse:
    return unavailable_collection("ipos")


@app.get("/api/v1/ipos/closed")
def closed_ipos() -> JSONResponse:
    return unavailable_collection("ipos")


@app.get("/api/v1/ipos/listed")
def listed_ipos() -> JSONResponse:
    return unavailable_collection("ipos")


@app.get("/api/v1/ipos/{slug}/subscription")
def subscription(slug: str) -> JSONResponse:
    return unavailable_collection("subscription")


@app.get("/api/v1/ipos/{slug}/gmp")
def gmp(slug: str) -> JSONResponse:
    return unavailable_collection("gmp")


@app.get("/api/v1/ipos/{slug}/prediction")
def prediction(slug: str) -> JSONResponse:
    return unavailable_collection("prediction")


@app.get("/api/v1/ipos/{slug}/financials")
def financials(slug: str) -> JSONResponse:
    return unavailable_collection("financials")


@app.get("/api/v1/ipos/{slug}/history")
def history(slug: str) -> JSONResponse:
    return unavailable_collection("history")


@app.get("/api/v1/compare")
def compare(slugs: str = "") -> JSONResponse:
    return unavailable_collection("compare")


@app.post("/api/v1/best-ipo")
def best_ipo() -> JSONResponse:
    return unavailable_collection("best-ipo")


@app.get("/api/v1/ipos/{slug}")
def ipo_detail(slug: str) -> JSONResponse:
    return JSONResponse(
        status_code=404,
        content={"error": {"code": "DATA_UNAVAILABLE", "message": UNAVAILABLE, "field": "ipo"}},
    )
