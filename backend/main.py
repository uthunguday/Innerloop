from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.schemas import UserData
from backend.service import analyze

app = FastAPI(title="InnerLoop API")

# ✅ ADD THIS BLOCK (CORS CONFIG)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "InnerLoop API running"}

@app.post("/analyze")
def analyze_user(data: UserData):
    try:
        result = analyze(data.entries)
        print(f"Analysis result: {result}")
        return result
    except Exception as e:
        print(f"Error in analysis: {e}")
        import traceback
        traceback.print_exc()
        return {"error": str(e)}
