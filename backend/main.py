from fastapi import FastAPI
from pydantic import BaseModel
from backend.model import generate_recipe

app = FastAPI()

class RecipeRequest(BaseModel):
    ingredients: str

@app.post("/ask")
def ask_recipe(data: RecipeRequest):
    recipe_text = generate_recipe(data.ingredients)
    return {"recipe": recipe_text}
