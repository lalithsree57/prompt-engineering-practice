# 08_prompt_structuring_basics.py

# Import helper function
from helper import get_completion

# Define the prompt
prompt = """
Role:
You are a resume writing assistant.

Task:
Rewrite the resume bullet point in a stronger professional way.

Context:
The candidate is applying for a DevOps Engineer role.

Input:
Worked on Jenkins and AWS for deployments.

Constraints:
- Keep it one sentence
- Use professional language
- Include measurable impact if possible

Output Format:
Return only the improved resume bullet point.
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