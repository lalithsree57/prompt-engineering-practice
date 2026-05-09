# 11_prompt_design_patterns.py

# Import helper function
from helper import get_completion

# Define the input text
input_text = """
The customer is unable to log in after resetting the password.
They are frustrated and need urgent help from support.
"""

# Define the prompt
prompt = f"""
Use the same input text and apply these prompt design patterns:

Input Text:
{input_text}

1. Classification:
Classify the ticket as Technical, Billing, Account, or General.

2. Extraction:
Extract the main issue and customer emotion.

3. Transformation:
Rewrite the message in a professional support note.

4. Generation:
Generate one short reply to the customer.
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