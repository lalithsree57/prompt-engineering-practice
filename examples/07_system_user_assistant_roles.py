# 07_system_user_assistant_roles.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
System Instruction:
You are a professional career coach. Give clear and polite answers.

User Request:
Rewrite this sentence professionally:
"I need a job fast. Please help me."

Model Response:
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