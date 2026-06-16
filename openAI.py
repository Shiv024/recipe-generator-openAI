import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.environ['OPENAI_API_KEY']
client = openai.OpenAI()

model = "gpt-4o-2024-08-06"

no_recipes = input("No of recipes (for example, 5): ")
ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")
filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}:"

messages = [{"role": "user", "content": prompt}]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    max_tokens=600,
    temperature=0.1
)

print("Recipes:")
print(response.choices[0].message.content)

old_prompt_result = response.choices[0].message.content
prompt_shopping = "Produce a shopping list, and please don't include ingredients that I already have at home:"
new_prompt = f"Given ingredients at home {ingredients} and these generated recipes: {old_prompt_result}, {prompt_shopping}"
messages = [{"role": "user", "content": new_prompt}]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    max_tokens=600,
    temperature=0
)

print("\n===== Shopping list =======\n")
print(response.choices[0].message.content)
