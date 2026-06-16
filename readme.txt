# Recipe Generator

A simple Python script that uses OpenAI's GPT-4o model to generate recipes based on ingredients you have, then produces a shopping list for whatever's missing.

## What it does

1. Asks you for a number of recipes, a list of ingredients, and an optional dietary filter (e.g. vegetarian, vegan, gluten-free)
2. Sends a prompt to OpenAI's API and prints back the generated recipes
3. Takes those recipes and your existing ingredients, sends a second prompt, and prints a shopping list of what you still need to buy

## Setup

### 1. Install dependencies

You'll be prompted to enter the number of recipes, your ingredients, and any dietary filter. The script will then print the recipes followed by a shopping list.

## Requirements

- Python 3.8+
- An OpenAI API key with available usage/credits

## Notes

This project uses the `gpt-4o-2024-08-06` model. You can change the `model` variable in `openAI.py` to use a different one if needed.

** created through microsoft's generative AI for beginners walkthrough **
