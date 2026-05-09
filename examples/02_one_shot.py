# 02_one_shot.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
Convert the informal sentence to a professional tone.

Example:
Informal: Hey, I need this done ASAP.
Professional: Could you please prioritize this task and complete it as soon as possible?

Now convert this:
Informal: I can't come today because I am busy.
Professional:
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