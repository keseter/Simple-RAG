import ollama
import os

model = "llama3.2"

# path to input and output file
input_file = "./data/grocery_list.txt"
output_file = "./data/categorized_grocery_list.txt"

# check if the input fiel exist

if not os.path.exists(input_file):
    print(f"Input file '{input_file}' not found")
    exit(1)


#Read the uncategorized grocery times from the input file
with open(input_file, "r") as f:
    items = f.read().strip()


# Prepare the prompt for the model
prompt = f"""
You are a strict grocery list categorizer.

Rules:
- Only use items from the original list.
- Do not add, assume, infer, or invent any new items.
- Do not include explanations or notes.
- Each original item must appear exactly once.
- Do not duplicate items across categories.
- Sort items alphabetically inside each category.
- If an item is not food, put it under Household.

Original grocery list:
{items}

Output format:

Category Name:
- Item
- Item
"""

# Send the prompt and get the response
try:
    response = ollama.generate(
    model=model,
    prompt=prompt,
    options={
        "temperature": 0,
        "top_p": 0.9,
        "repeat_penalty": 1.1
    }
)
    generated_text = response.get("response", "")
    print("==== Categorized List: ===== \n")
    print(generated_text)

    # Write the categorized list to the output file
    with open(output_file, "w") as f:
        f.write(generated_text.strip())

    print(f"Categorized grocery list has been saved to '{output_file}'.")
except Exception as e:
    print("An error occurred:", str(e))