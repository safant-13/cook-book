from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from config import APP_NAME, APP_VERSION, DEBUG
from rag_pipeline import recipe_rag
from vector_store import vector_store

# Initialize FastAPI app
app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="A RAG-based recipe recommendation system"
)

# Initialize templates
templates = Jinja2Templates(directory="templates")

# Pydantic models
class IngredientRequest(BaseModel):
    ingredients: str
    max_recipes: Optional[int] = 3

class RecipeResponse(BaseModel):
    success: bool
    message: str
    recipes: List[dict]
    context: Optional[str] = None

# Initialize vector store with sample data
@app.on_event("startup")
async def startup_event():
    """Initialize the vector store with sample data on startup"""
    try:
        vector_store.initialize_with_sample_data()
        print("✅ Vector store initialized successfully")
    except Exception as e:
        print(f"❌ Error initializing vector store: {e}")

# Routes
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main web interface"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/search", response_model=RecipeResponse)
async def search_recipes(request: IngredientRequest):
    """
    Search for recipes based on ingredients
    """
    try:
        if not request.ingredients.strip():
            raise HTTPException(status_code=400, detail="Ingredients cannot be empty")
        
        result = recipe_rag.search_and_generate(
            user_ingredients=request.ingredients,
            max_recipes=request.max_recipes
        )
        
        return RecipeResponse(**result)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error searching recipes: {str(e)}")

@app.get("/api/recipes")
async def get_all_recipes():
    """Get all available recipes"""
    try:
        recipes = vector_store.search_recipes("", n_results=50)  # Get all recipes
        return {"recipes": recipes}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving recipes: {str(e)}")

@app.get("/api/recipe/{recipe_id}")
async def get_recipe_by_id(recipe_id: str):
    """Get a specific recipe by ID"""
    try:
        recipe = recipe_rag.get_recipe_details(recipe_id)
        if not recipe:
            raise HTTPException(status_code=404, detail="Recipe not found")
        return recipe
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving recipe: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "app": APP_NAME, "version": APP_VERSION}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=DEBUG
    )
