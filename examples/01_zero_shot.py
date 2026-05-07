# 01_zero_shot.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
Summarize the following in simple English:

Artificial intelligence is transforming businesses by automating repetitive tasks and improving productivity.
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