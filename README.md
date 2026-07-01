# Prompt Engineering Framework

A robust Python framework for managing, validating, and rendering LLM prompts using **Pydantic** and **Jinja2**. Designed for production-grade AI applications where prompt versioning, validation, and separation of concerns are essential.

## Architecture

```
prompt-framework/
├── pyproject.toml              # Package configuration and dependencies
├── src/
│   └── prompt_engine/          # Core framework package
│       ├── __init__.py         # Public API exports
│       ├── schema.py           # Pydantic BaseModel for template validation
│       ├── loader.py           # File system template loader (YAML/JSON)
│       ├── engine.py           # Jinja2 rendering engine
│       ├── chaining.py         # Sequential prompt chain executor
│       └── exceptions.py       # Custom exception classes
├── templates/                  # 10 example templates (5 patterns × 2 each)
├── tests/                      # Test directory (optional)
├── examples.py                 # Comprehensive demonstration script
└── README.md                   # This file
```

### Data Flow

1. **Storage Layer** — Templates are stored as `.yaml` or `.json` files on disk.
2. **Template Loader** — Scans a directory, parses each file into a dictionary.
3. **Pydantic Validator** — Validates the dictionary against `PromptTemplate` schema.
4. **Jinja2 Render Engine** — Injects runtime variables into the validated template.
5. **Chaining Manager** — Passes state between sequentially rendered prompts.

## Installation

### Prerequisites

- Python 3.10+
- pip

### Setup

```bash
# Clone the repository
git clone <repo-url>
cd prompt-framework

# (Recommended) Create a virtual environment
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows

# Install the package in editable mode
pip install -e .
```

## Template Schema

Every template must conform to the following Pydantic schema:

| Field            | Type     | Description                                           |
|------------------|----------|-------------------------------------------------------|
| `name`           | `str`    | Unique identifier for the template                    |
| `description`    | `str`    | Human-readable explanation of the prompt's purpose    |
| `input_variables`| `List[str]` | List of variable names that must be provided at runtime |
| `template`       | `str`    | The prompt string using Jinja2 syntax                 |

### Example YAML Template

```yaml
name: zero_shot_summarize
description: Summarize a given article or passage
input_variables:
  - article
  - max_words
template: >
  Summarize the following article in at most {{ max_words }} words.

  Article:
  {{ article }}

  Summary:
```

## Usage

### Loading Templates

```python
from prompt_engine import TemplateLoader

loader = TemplateLoader("templates/")
templates = loader.load_all()

# Access a specific template
template = templates["zero_shot_summarize"]
```

### Rendering a Prompt

```python
from prompt_engine import TemplateLoader, RenderEngine

loader = TemplateLoader("templates/")
templates = loader.load_all()
engine = RenderEngine()

result = engine.render(
    templates["zero_shot_summarize"],
    article="Your article text here...",
    max_words=50,
)
print(result)
```

### Error Handling

```python
from prompt_engine import MissingVariableError

try:
    engine.render(templates["zero_shot_summarize"], article="Missing max_words variable")
except MissingVariableError as e:
    print(f"Validation error: {e}")
```

### Prompt Chaining

```python
from prompt_engine import TemplateLoader, RenderEngine, PromptChain

loader = TemplateLoader("templates/")
templates = loader.load_all()
engine = RenderEngine()
chain = PromptChain(engine)

outputs = chain.execute(
    [templates["zero_shot_summarize"], templates["chain_of_thought_reasoning"]],
    {"article": "...", "max_words": 40, "question": "..."},
)
```

## Template Patterns

The framework ships with 10 templates demonstrating 5 fundamental prompt engineering techniques:

### 1. Zero-Shot
Direct instruction with no prior examples. Simple and effective for well-defined tasks.

- `zero_shot_classify.yaml` — Classify text into categories
- `zero_shot_summarize.yaml` — Summarize an article

### 2. Few-Shot
Provides the model with input-output examples before the target query. Uses Jinja2 `{% for %}` loops.

- `few_shot_sentiment.yaml` — Sentiment classification with examples
- `few_shot_translate.yaml` — Translation with bilingual examples

### 3. Chain-of-Thought (CoT)
Elicits step-by-step reasoning before producing a final answer. Reduces errors on complex tasks.

- `chain_of_thought_reasoning.yaml` — General problem solving with `<reasoning>` tags
- `chain_of_thought_math.yaml` — Math word problem solving

### 4. Role-Based
Assigns a specific persona to the model, constraining tone, vocabulary, and domain knowledge.

- `role_based_expert.yaml` — Domain expert with configurable persona
- `role_based_coach.yaml` — Professional life coach persona

### 5. Structured Output
Forces the model to respond in a strictly parsable format (JSON).

- `structured_output_json.yaml` — Extract structured data as JSON
- `structured_output_entity.yaml` — Named entity recognition as JSON array

## Development

### Running the Demo

```bash
python examples.py
```

### Running Tests

```bash
pip install -e ".[dev]"
pytest tests/
```

## FAQ

**Q: Do I need an LLM API key?**  
No. This framework generates prompt strings. No external API calls are made.

**Q: What if a variable is in `input_variables` but unused in the template?**  
The engine will not raise an error. The variable is simply ignored during rendering. This is considered poor template design but is not a fatal error.

**Q: How do I pass complex data (lists, dicts) to templates?**  
Just pass them as keyword arguments. Jinja2 natively handles iteration and attribute access.

**Q: Why use `StrictUndefined`?**  
It ensures Jinja2 throws an error immediately if a template references a variable not present in the context, catching bugs early.

## License

MIT
