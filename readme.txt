# Recipe Generator

A simple Python script that uses OpenAI's GPT-4o model to generate recipes based on ingredients you have, then produces a shopping list for whatever's missing.

## What it does

1. Asks you for a number of recipes, a list of ingredients, and an optional dietary filter (e.g. vegetarian, vegan, gluten-free)
2. Sends a prompt to OpenAI's API and prints back the generated recipes
3. Takes those recipes and your existing ingredients, sends a second prompt, and prints a shopping list of what you still need to buy

## Setup

### 1. Install dependencies