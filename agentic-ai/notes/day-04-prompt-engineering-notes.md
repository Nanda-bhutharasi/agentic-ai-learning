# Day 4 – Prompt Engineering

## Learning goals
Design effective prompts, structure LLM requests, improve prompt quality, protect applications from prompt injection, and validate model outputs before using them.

## 1. Prompt Engineering Fundamentals
Prompt engineering is the practice of designing and refining instructions given to an LLM so it produces useful, relevant, and reliable responses.

A clear prompt can include:
- **Role:** What perspective should the model take?
- **Task:** What should the model do?
- **Context:** What background information does it need?
- **Constraints:** What rules or limits must it follow?

Example:
```text
Role: You are a Java tutor.
Task: Explain inheritance.
Context: The learner knows basic Java classes.
Constraints: Use simple language and one practical example.
```

## 2. Zero-Shot Prompting
Zero-shot prompting asks the model to perform a task without providing examples.

```text
Classify this review as positive, negative, or neutral:
"The delivery was quick and the product is excellent."
```

## 3. Few-Shot Prompting
Few-shot prompting provides examples to show the model the expected pattern or format. It does not train or fine-tune the model.

```text
Review: "Very helpful support."
Sentiment: Positive

Review: "The product arrived broken."
Sentiment: Negative

Review: "The package arrived today."
Sentiment:
```

## 4. Structured Prompting
Structured prompting organises instructions into clear sections, such as role, task, context, rules, and output format. This makes prompts easier to read and maintain.

## 5. Structured Output
Structured output asks the model to return data in a predictable format, such as JSON.

```json
{
  "name": "Priya",
  "age": 25,
  "city": "Hyderabad"
}
```

An API's JSON mode can make valid JSON formatting more reliable, but it does not guarantee correct keys, data types, or business meaning. Validate the parsed result in application code.

## 6. Dynamic Prompting
Dynamic prompting inserts runtime values into a prompt.

```python
name = "Priya"
prompt = f"Write a welcome message for {name}."
```

## 7. Prompt Templates
A prompt template is a reusable prompt structure containing placeholders.

```python
prompt_template = """
You are an assistant.

Task:
{task}

User content:
{content}
"""
```

The application fills the placeholders at runtime.

## 8. System Messages and User Messages
- **System message:** Sets the assistant's role, behaviour, and general instructions.
- **User message:** Contains the user's request or input for the current interaction.

Keeping them separate makes instructions and user-provided content easier to manage.

## 9. Chain-of-Thought Prompting
Chain-of-thought prompting encourages a model to work through a problem in intermediate steps or provide an explanation. It does not train the model. Applications should ask for concise explanations or verifiable steps rather than depend on private internal reasoning.

## 10. Role-Based Prompting
Role-based prompting assigns a role or perspective to guide the response.

```text
Act as an experienced Python tutor.
Explain Python dictionaries to a beginner.
```

A role guides tone and perspective but does not guarantee correctness.

## 11. Contextual Prompting
Contextual prompting supplies relevant background information.

```text
The learner knows Python basics but has not used classes.
Explain object-oriented programming at a beginner level.
```

Context supplied in one independent API request is not automatically remembered in a later request. The application must provide it again or implement a memory mechanism.

## 12. Prompt Chaining
Prompt chaining connects multiple steps, where the output of one model call becomes input to a later step.

Example:
1. Extract key points from a document.
2. Use those points to draft a summary.
3. Check the summary against the extracted points.

Not every step needs an LLM; ordinary code or document-processing libraries may perform some steps. Chaining can add latency and API cost and does not automatically improve quality.

## 13. Prompt Iteration
Prompt iteration means repeatedly testing and improving a prompt:
1. Write an initial prompt.
2. Test it with representative inputs.
3. Inspect weak responses.
4. Change the prompt.
5. Test again.

## 14. Prompt Evaluation
Prompt evaluation measures how well a prompt performs across test cases. Criteria can include accuracy, relevance, completeness, consistency, and format compliance.

**Difference:** Iteration is the process of improving a prompt; evaluation is the process of measuring its performance.

## 15. Prompt Injection and Security
Prompt injection occurs when malicious instructions are included in user input or external content in an attempt to influence the model in unintended ways.

- **Direct prompt injection:** Malicious instructions are supplied directly by a user.
- **Indirect prompt injection:** Malicious instructions are hidden in external content the model processes, such as a webpage, email, or document.

Safeguards:
- Do not rely on system prompts alone as a security boundary.
- Enforce permissions in application code.
- Validate model outputs.
- Keep secrets such as API keys out of prompts and model-visible content.
- Require human approval for sensitive actions.
- Treat external content as untrusted input.

## 16. Output Validation
Output validation checks whether an LLM response is suitable for the application before it is used.

A useful sequence:
1. **Format validation / parsing:** Can the JSON text be parsed?
2. **Schema validation:** Are expected fields present and data types correct?
3. **Business validation:** Do values satisfy application rules?

```python
import json

result = '{"name": "Rahul", "age": 25}'
data = json.loads(result)  # JSON text becomes a Python object

if not isinstance(data, dict):
    raise ValueError("Expected a JSON object.")

required_fields = ["name", "age"]
for field in required_fields:
    if field not in data:
        raise ValueError(f"Missing field: {field}")

if data["age"] is not None and type(data["age"]) is not int:
    raise ValueError("Age must be an integer or None")

if data["age"] is not None and not 0 <= data["age"] <= 120:
    raise ValueError("Age must be between 0 and 120")
```

In Python, `bool` is a subclass of `int`, so `type(value) is int` rejects `True` and `False` as ages.

**Parsing vs validation:**
- Parsing converts JSON text into a Python object.
- Validation checks whether that object has the expected structure, types, and acceptable values.

---

# Practical Project – Smart Information Extractor

## Goal
Build a command-line Python application that accepts a sentence and extracts:
- `name`
- `age`
- `city`
- `profession`

The application uses the Groq chat completions API and requests JSON output.

## Prompt template
```python
prompt_template = """
Extract the following information:
- name
- age
- city
- profession

Rules:
1. Age must be an integer.
2. Return all four keys.
3. If information is missing, use null.
4. Do not invent information.
5. Return only a valid JSON object.

Text: {text}
"""
```

## Example input
```text
Suresh works as a Java developer.
```

## Example output
```json
{
  "name": "Suresh",
  "age": null,
  "city": null,
  "profession": "Java developer"
}
```

JSON `null` becomes Python `None` after `json.loads()`.

## Validation implemented
The project checks:
- User input is not empty.
- The API request succeeds.
- The response can be parsed as JSON.
- The parsed response is a dictionary.
- All four required keys exist.
- Age is an integer or `None`.
- Age is between 0 and 120 when provided.

An age of `125` should be rejected by business validation even if the LLM returns valid JSON.

## Error handling
The project uses `try` / `except` around the API request and JSON parsing so common failures can be reported clearly.

For a production application, prefer handling specific SDK/API exceptions and validating all fields—not just age. A schema-validation library such as Pydantic is a useful next step.

---

## Day 4 Revision Checklist
- [ ] Explain prompt engineering.
- [ ] Distinguish zero-shot and few-shot prompting.
- [ ] Explain structured prompts and prompt templates.
- [ ] Distinguish system and user messages.
- [ ] Explain dynamic and contextual prompting.
- [ ] Explain prompt chaining.
- [ ] Distinguish prompt iteration and evaluation.
- [ ] Explain direct and indirect prompt injection.
- [ ] Distinguish JSON parsing from output validation.
- [ ] Explain format, schema, type, and business validation.
- [ ] Walk through the Smart Information Extractor workflow.

## Key takeaway
Treat an LLM response as data from an external, probabilistic system—not as automatically trustworthy application data. Use clear prompts to guide the model, then validate its output in your own code before relying on it.
