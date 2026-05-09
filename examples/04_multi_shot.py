# 04_multi_shot.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
Label the support ticket category as Billing, Technical, Account, or General.

Ticket: I was charged twice this month.
Category: Billing

Ticket: My password reset link is not working.
Category: Account

Ticket: The website keeps crashing when I upload a file.
Category: Technical

Ticket: Can you tell me your office hours?
Category: General

Ticket: I cannot log in after changing my email.
Category: Account

Ticket: My invoice amount is incorrect.
Category: Billing

Ticket: The mobile app freezes on the login screen.
Category:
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