# 05_chain_of_thought.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
Solve the problem step by step, then give the final answer.

A company spends $500 per month on cloud hosting.
They also spend $200 per month on monitoring tools.
If they reduce cloud hosting cost by 20%, what is the new total monthly cost?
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