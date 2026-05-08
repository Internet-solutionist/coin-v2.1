from fastapi import FastAPI
from agents.orchestrator import Orchestrator

app = FastAPI(title="CoIn v2.1 - Sovereign AI Trading Firm")

orchestrator = Orchestrator()

@app.get("/")
def health():
    return {"status": "CoIn Trading Firm is alive", "philosophy": "We insure against the market"}

@app.post("/cycle")
async def run_cycle(ticker: str = "BTC-USD", capital: float = 100000):
    result = await orchestrator.cycle(ticker, capital)
    return result