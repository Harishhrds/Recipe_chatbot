from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
import json

# Load pre-trained small model
MODEL_NAME = "distilgpt2"  # lightweight for local
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

# Load recipes dataset
with open("data/recipes.json", "r") as f:
    recipes = json.load(f)

def generate_recipe(ingredients):
    # Simple retrieval + LLM prompt
    prompt = f"Generate a recipe using: {ingredients}\nRecipe:"
    inputs = tokenizer.encode(prompt, return_tensors="pt")
    outputs = model.generate(
        inputs,
        max_length=150,
        num_return_sequences=1,
        do_sample=True,
        top_k=50,
        top_p=0.95,
        repetition_penalty=1.2,
        no_repeat_ngram_size=2

    )
    text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    # Clean the response after the prompt
    return text.split("Recipe:")[-1].strip()

if __name__ == "__main__":
    test_input = "egg, onion"
    recipe = generate_recipe(test_input)
    print("Input Ingredients:", test_input)
    print("Generated Recipe:", recipe)
