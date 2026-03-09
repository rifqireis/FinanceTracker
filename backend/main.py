from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# PENTING: Agar React bisa memanggil API ini nanti
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # Port default Vite/React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Berhasil", "pesan": "Backend Finance Tracker Siap!"}

@app.get("/api/dummy-data")
def get_data():
    return {
        "project": "Final Striker - Finance Tracker",
        "author": "Rifqi",
        "npm": "G1A025003"
    }