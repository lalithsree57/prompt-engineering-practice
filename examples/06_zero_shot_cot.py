# 06_zero_shot_cot.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
Solve the problem step by step, then give the final answer.

I want to save $1,200 in 6 months.
How much money should I save each month?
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