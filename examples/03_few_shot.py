# 03_few_shot.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
Classify the sentiment as Positive, Negative, or Neutral.

Text: I love this product. It works perfectly.
Sentiment: Positive

Text: The service was slow and disappointing.
Sentiment: Negative

Text: The meeting is scheduled for 3 PM.
Sentiment: Neutral

Text: The app is easy to use and very helpful.
Sentiment:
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