from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Initialize the FastAPI app
app = FastAPI()

# --- CORS (Cross-Origin Resource Sharing) Middleware ---
# This is crucial for allowing your Netlify frontend to request data from this backend.
# Add the URL of your deployed Netlify site here.
# You can also use "*" to allow all origins for the prototype.
origins = [
    "http://localhost:3000", # For local development
    # "https://your-netlify-site-name.netlify.app" # IMPORTANT: Add your live frontend URL here
    "*" # Using wildcard for simplicity in prototype
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Sample Data Generation ---
# In a real application, this data would come from your data collection engine and database.
# For this prototype, we are hardcoding it.
def get_sample_data():
    """Generates a sample data structure for the dashboard."""
    return {
        "summary": {
            "landscapeArchitecture": {"title": "Landscape Architecture", "score": 78},
            "techops": {"title": "TechOps", "score": 85},
            "observability": {"title": "Observability", "score": 65},
            "businessResiliency": {"title": "Business Resiliency", "score": 92},
            "securityCompliance": {"title": "Security Compliance", "score": 71}
        },
        "historicalTrend": {
            "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
            "data": [65, 68, 72, 70, 75, 78, 80, 82, 81, 79, 85, 88]
        },
        "topRisks": [
            { "id": 1, "title": "Unencrypted RFC Connections", "category": "Security Compliance", "system": "ECC-PRD", "priorityScore": 95 },
            { "id": 2, "title": "Missing Critical Security Notes", "category": "Security Compliance", "system": "S4H-PRD", "priorityScore": 91 },
            { "id": 3, "title": "Low DB Memory Allocation", "category": "Observability", "system": "BW-HANA", "priorityScore": 88 },
            { "id": 4, "title": "Untested DR Plan", "category": "Business Resiliency", "system": "ECC-PRD", "priorityScore": 85 },
            { "id": 5, "title": "Hardcoded Credentials in Z-Code", "category": "Security Compliance", "system": "ECC-DEV", "priorityScore": 82 }
        ]
    }

# --- API Endpoint ---
@app.get("/api/assessment")
async def get_assessment_data():
    """Endpoint to serve the SAP landscape assessment data."""
    return get_sample_data()

# Health check endpoint
@app.get("/")
async def root():
    return {"message": "SAP Cockpit Backend is running"}