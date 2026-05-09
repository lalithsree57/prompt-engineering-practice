# 09_prompt_reuse_versioning.py

# Import helper function
from helper import get_completion

# Define prompt version 1
prompt_v1 = """
Write a resume bullet about Jenkins.
"""

# Define prompt version 2
prompt_v2 = """
Role:
You are a DevOps resume expert.

Task:
Write one strong resume bullet point.

Context:
The candidate used Jenkins, Git, Maven, and AWS to automate CI/CD deployments.

Constraints:
- Keep it one sentence
- Make it ATS-friendly
- Include measurable impact
- Use action verbs

Output Format:
Return only one bullet point.
"""

# Send prompts to model
response_v1 = get_completion(prompt_v1)
response_v2 = get_completion(prompt_v2)

# Print prompt version 1
print("PROMPT VERSION 1:")
print("-" * 50)
print(prompt_v1)

# Print response version 1
print("\nRESPONSE VERSION 1:")
print("-" * 50)
print(response_v1)

# Print prompt version 2
print("\nPROMPT VERSION 2:")
print("-" * 50)
print(prompt_v2)

# Print response version 2
print("\nRESPONSE VERSION 2:")
print("-" * 50)
print(response_v2)