from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import os
from dotenv import load_dotenv

from services.ai_processor import AIProcessor
from services.component_generator import ComponentGenerator
from models.screen_spec import ScreenSpecification, UIComponent, Theme

# Load environment variables
load_dotenv()

app = FastAPI(
    title="AI Screen Builder API",
    description="Convert natural language descriptions into UI components",
    version="1.0.0"
)

# Allow frontend origin
origins = [
    "http://localhost:4200",   # Angular dev server
    "http://127.0.0.1:4200",   # sometimes browsers use 127.0.0.1
    "http://localhost:3000",   # React dev server
]

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
ai_processor = AIProcessor()
component_generator = ComponentGenerator()

class PromptRequest(BaseModel):
    prompt: str
    screen_type: Optional[str] = None
    theme_preferences: Optional[Dict[str, str]] = None

class ScreenResponse(BaseModel):
    success: bool
    screen_spec: Optional[ScreenSpecification] = None
    components: Optional[List[Dict[str, Any]]] = None
    error: Optional[str] = None

@app.get("/")
async def root():
    return {"message": "AI Screen Builder API", "version": "1.0.0"}

@app.post("/generate-screen", response_model=ScreenResponse)
async def generate_screen(request: PromptRequest):
    """
    Main endpoint: Convert natural language prompt to UI components
    """
    try:
        # Step 1: Process natural language prompt
        screen_spec = await ai_processor.process_prompt(
            prompt=request.prompt,
            screen_type=request.screen_type,
            theme_preferences=request.theme_preferences
        )
        
        # Step 2: Generate React components
        components = await component_generator.generate_components(screen_spec)
        
        return ScreenResponse(
            success=True,
            screen_spec=screen_spec,
            components=components
        )
        
    except Exception as e:
        return ScreenResponse(
            success=False,
            error=str(e)
        )

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ai-screen-builder"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
