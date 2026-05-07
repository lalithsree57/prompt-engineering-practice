# 10_json_prompting_structured_outputs.py

# Import helper function
from helper import get_completion

# Import json module
import json

# Define the prompt
prompt = """
Return only valid JSON.

Create a profile for a DevOps Engineer with these fields:
name, role, skills, experience_years
"""

# Send prompt to model
response = get_completion(prompt)

# Print prompt clearly
print("PROMPT:")
print("-" * 50)
print(prompt)

# Print raw response
print("\nRAW RESPONSE:")
print("-" * 50)
print(response)

# Convert JSON string into Python dictionary
data = json.loads(response)

# Print parsed JSON output
print("\nPARSED JSON:")
print("-" * 50)
print(data)

# Print one specific field
print("\nROLE:")
print("-" * 50)
print(data["role"])