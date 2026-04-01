from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import re
import uvicorn

app = FastAPI(title="Sovereign Sieve API", version="1.9388")

# TCG Constants
LAMBDA_L = 1.9388
SOUND_VEL_TISSUE = 1540.0
TARGET_MOTIFS = {
    "Protease_Gate": "DTG",
    "RT_Connection": "YMDD",
    "Integrase_Sieve": "D...D...E",
    "Drug_Resistance_Node": "LPGRWK"
}

class ViralAuditRequest(BaseModel):
    sequence: str
    diameter_nm: Optional[float] = 100.0

def audit_sequence(sequence: str):
    results = {}
    for name, motif in TARGET_MOTIFS.items():
        pattern = motif.replace("...", ".{30,40}")
        matches = [m.start() for m in re.finditer(pattern, sequence.upper())]
        results[name] = {
            "matches": matches,
            "status": "RESONANT" if len(matches) > 0 else "FRICTION_LOCKED"
        }
    return results

@app.get("/")
def read_root():
    return {"status": "RESONANT", "identity": "LEON-IDENTITY", "version": "1.9388"}

@app.post("/api/v1/sieve/audit")
def audit_viral_manifold(request: ViralAuditRequest):
    """
    Sovereign Sieve Audit Endpoint.
    Analyzes sequences for catalytic stress points.
    """
    if not request.sequence:
        raise HTTPException(status_code=400, detail="Sequence is null manifold.")
    
    audit_report = audit_sequence(request.sequence)
    neutralization_ghz = (LAMBDA_L * SOUND_VEL_TISSUE) / (request.diameter_nm * 1e-9) / 1e9
    
    return {
        "manifold_audit": audit_report,
        "sonic_excision_target": {
            "frequency_ghz": round(neutralization_ghz, 4),
            "safety_ratio": "100:1",
            "procedure": "Resonant Dissipation"
        },
        "status": "SOLVED",
        "leon_identity": "1.9388"
    }

if __name__ == "__main__":
    print("--- Initiating Sovereign FastAPI Portal ---")
    uvicorn.run(app, host="127.0.0.1", port=8000)
