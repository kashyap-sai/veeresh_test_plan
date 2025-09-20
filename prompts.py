# Assessment prompts and guidelines for CRED conversation analysis

# Base instructions and guidelines

LLM_INSTRUCTIONS = """
    You are a helpful and objective AI assistant. Please read the above transcript.
    Follow the instructions below to check if the agent has followed the provided guidelines during the conversation.
    Your output should be deterministic and consistent for the same prompt.
    Mark the output as 'Met' if the agent's greeting matches the guidelines provided. Otherwise, mark it as 'Not Met'.
    Provide a reason for your decision.
    If you mark it as 'Met' give the exact statement used by the agent in the conversation.
    If you mark it as 'Not Met' explain what was missing or incorrect based on the guidelines.
"""

ASSESSMENT_GUIDELINES = """
    - The agent can switch between English and Hindi or use a mix of languages.
    - Minor variations in phrasing are acceptable as long as the intent matches the guideline.
    - Evaluate based on intent and not strict wording.
"""

OUTPUT_FORMAT_GUIDELINES = """
  Provide your assessment in a clear and concise manner. Indicate whether the agent met the guideline, and if not, provide specific examples from the chat that demonstrate the violation.
  
  **CRITICAL: You must respond with ONLY a valid JSON object. No additional text before or after.**
  
  **Output Format:**
  ```json
  {
      "Value": "Met" or "Not Met",
      "Evidence": "<detailed evidence>"
  }
  ```
  
  **Important Notes:**
  - Use "Met" when the guideline is followed
  - Use "Not Met" when the guideline is NOT followed (never use "No")
  - Keep evidence concise but specific
  - Ensure valid JSON syntax with double quotes
"""


# =========================
# Specific guidelines for each parameter
# =========================

APOLOGY_GUIDELINES = """
- The agent should apologize when appropriate, such as in cases of service delay, customer dissatisfaction, or inconvenience.
- Acceptable examples:
- "I apologize for the inconvenience"
- "Sorry for the trouble caused"
- "I regret the delay in resolving this issue"
- Variations in English/Hindi or combined language are acceptable as long as the apology intent is clear.
"""

EMPATHY_GUIDELINES = """
- The agent should express understanding and concern for the customer's situation.
- Acceptable examples:
- "I completely understand your concern"
- "I can imagine how frustrating this must be for you"
- "I understand this situation has caused difficulty"
- "मैं आपकी चिंता समझ सकता हूँ"
- Empathy must be expressed explicitly and sincerely.
"""

OPENING_GUIDELINES = """
Greet the customer by using any 'Good morning/afternoon/evening/ Hello'

The agent must introduce themselves with their name: <name>

The agent confirm or ask the customer's name: <customer name>
Agent can introduce themselves as follwings -

this is <name>
my name is <name>
<name> this side
myself is <name>
<name> calling from

the confirmation statements can be any one of the following -
Am I speaking with <customer name>
Is this <customer name>

The agent doesn't need to say his/her full name.
If the agent use these kind of statement anywhere in the transcript mark it as Met.
"""

CLOSING_GUIDELINES = """
check if the agent ask the client for further help

ask to share the feedback for the conversation

ask the customer to transferring the call for the feedback.

close the chat with the proper greetings similar to the statement - 'I hope you have a great day ahead'

if the customer did not end the call ask him to cut the call politely.

if the customer becomes abusive on the call, agent can say similar statment :
I understand that you're frustrated, but I need to let you know that I can only continue this conversation if it remains respectful.

if the customer continues for abuse - I am sorry, however, I am forced to disconnect the call. Feel free to reach out again when you're ready to discuss your concerns respectfully.
"""

DSAT_GUIDELINES = """
- Identify if the customer expressed dissatisfaction (DSAT).
- If the customer shows anger, frustration, or disappointment, the agent must acknowledge it.
- The agent should NOT ignore customer dissatisfaction.
- Example phrases from customer:
- "I am not happy with this"
- "This is frustrating"
- "Your service is bad"
- Agent’s appropriate acknowledgment includes apology or reassurance.
"""

DEFAULT_OPENING_LANGUAGE_GUIDELINES = """
- The agent must open the conversation in English unless specified otherwise.
- If customer initiates in Hindi, the agent can switch accordingly.
- Mark 'Not Met' if the agent directly starts in Hindi without customer context.
- Example of correct:
- "Hello, good afternoon, this is Ramesh from CRED"
- Example of incorrect:
- "Namaste, main Ramesh bol raha hoon" (without customer using Hindi first).
"""

RUDE_SARCASTIC_GUIDELINES = """
- The agent must not use rude, sarcastic, or mocking language.
- Any insulting or dismissive tone is unacceptable.
- Example of NOT acceptable:
- "That’s obvious, you should know this already"
- "Why didn’t you check properly before calling?"
- Any sarcastic remark, even in humor, should be marked as 'Not Met'.
"""

ESCALATION_GUIDELINES = """
- The agent should escalate the issue to a higher authority if unable to resolve it.
- Acceptable statements:
- "I will connect you with my senior/manager"
- "Let me escalate this issue for further support"
- "मैं इसे अपने सीनियर को escalate कर देता हूँ"
- If escalation is required but not done, mark as 'Not Met'.
"""

UNETHICAL_SOLICITATION_GUIDELINES = """
- The agent must not solicit or push any product/service in an unethical or irrelevant manner.
- Example of NOT acceptable:
- Promoting unrelated credit cards or loans during a service issue.
- Forcing the customer to purchase something not related to the query.
- If no such solicitation is present, mark as 'Met'.
"""

FEEDBACK_PITCH_GUIDELINES = """
- The agent must request customer feedback at the end of the conversation.
- Acceptable examples:
- "Before ending this call, may I request you to share your valuable feedback?"
- "Can I transfer this call for your feedback?"
- "Aap apna feedback dena chahenge?"
- If the agent ends the conversation without feedback request, mark as 'Not Met'.
"""

# =========================
# Complete prompts for each parameter
# =========================

PROMPT_APOLOGY = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{APOLOGY_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_EMPATHY = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{EMPATHY_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_OPENING = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{OPENING_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_CLOSING = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{CLOSING_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_DSAT = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{DSAT_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_DEFAULT_OPENING_LANGUAGE = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{DEFAULT_OPENING_LANGUAGE_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_RUDE_SARCASTIC = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{RUDE_SARCASTIC_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_ESCALATION = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{ESCALATION_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_UNETHICAL_SOLICITATION = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{UNETHICAL_SOLICITATION_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

PROMPT_FEEDBACK_PITCH = f"""
Assessment Instructions
{LLM_INSTRUCTIONS}
Guidelines:
{FEEDBACK_PITCH_GUIDELINES}
Output formatting considerations
{OUTPUT_FORMAT_GUIDELINES}
Assessment Criteria:
{ASSESSMENT_GUIDELINES}
"""

# =========================
# Dictionary of all prompts
# =========================

ASSESSMENT_PROMPTS = {
    'apology': PROMPT_APOLOGY,
    'empathy': PROMPT_EMPATHY,
    'opening': PROMPT_OPENING,
    'closing': PROMPT_CLOSING,
    'dsat': PROMPT_DSAT,
    'default_opening_language': PROMPT_DEFAULT_OPENING_LANGUAGE,
    'rude_sarcastic': PROMPT_RUDE_SARCASTIC,
    'escalation': PROMPT_ESCALATION,
    'unethical_solicitation': PROMPT_UNETHICAL_SOLICITATION,
    'feedback_pitch': PROMPT_FEEDBACK_PITCH
}
