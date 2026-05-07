# 12_prompt_tuning_vs_instruction_tuning.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
Explain the difference between:
1. Prompt engineering
2. Prompt tuning
3. Instruction tuning

Use simple English and short bullet points.
"""

# Send prompt to model
response = get_completion(prompt)

# Print prompt clearly
print("PROMPT:")
print("-" * 50)
print(prompt)

# Print response clearly
print("\nRESPONSE:")
print("-" * 50)
print(response)

# Print personal clarification note
print("\nMY NOTE:")
print("-" * 50)
print("Prompt engineering is what API users usually do by writing better instructions.")
print("Prompt tuning and instruction tuning are training-side concepts used to improve model behavior.")