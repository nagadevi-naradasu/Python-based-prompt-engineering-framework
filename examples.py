import logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

from pathlib import Path
from src.prompt_engine import TemplateLoader, RenderEngine, PromptChain, MissingVariableError

TEMPLATES_DIR = Path(__file__).parent / "templates"


def main():
    print("=" * 70)
    print("PROMPT ENGINEERING FRAMEWORK - DEMONSTRATION")
    print("=" * 70)

    # ---- Step 1: Load all templates ----
    print("\n[1] Loading templates from disk...\n")
    loader = TemplateLoader(str(TEMPLATES_DIR))
    templates = loader.load_all()

    print(f"\nSuccessfully loaded {len(templates)} templates:")
    for name in templates:
        print(f"  - {name}")

    engine = RenderEngine()

    # ---- Step 2: Zero-Shot ----
    print("\n" + "=" * 70)
    print("[2] ZERO-SHOT PATTERN")
    print("=" * 70)

    zs_template = templates["zero_shot_summarize"]
    rendered_zs = engine.render(
        zs_template,
        article=(
            "Artificial intelligence has transformed many industries. "
            "From healthcare to finance, machine learning models are being deployed "
            "to automate tasks, improve decision-making, and personalize user experiences. "
            "However, challenges around bias, interpretability, and regulation remain significant."
        ),
        max_words=30,
    )
    print("Rendered Zero-Shot Summarize prompt:")
    print(rendered_zs)
    print()

    # ---- Step 3: Few-Shot ----
    print("=" * 70)
    print("[3] FEW-SHOT PATTERN")
    print("=" * 70)

    fs_template = templates["few_shot_sentiment"]
    rendered_fs = engine.render(
        fs_template,
        examples=[
            {"text": "I love this product!", "sentiment": "Positive"},
            {"text": "This is the worst experience ever.", "sentiment": "Negative"},
            {"text": "The package arrived on time.", "sentiment": "Neutral"},
        ],
        target_text="Absolutely fantastic service and quality!",
    )
    print("Rendered Few-Shot Sentiment prompt:")
    print(rendered_fs)
    print()

    # ---- Step 4: Chain-of-Thought ----
    print("=" * 70)
    print("[4] CHAIN-OF-THOUGHT PATTERN")
    print("=" * 70)

    cot_template = templates["chain_of_thought_reasoning"]
    rendered_cot = engine.render(
        cot_template,
        question="If a train travels at 60 miles per hour for 2.5 hours, how far does it go?",
    )
    print("Rendered Chain-of-Thought prompt:")
    print(rendered_cot)
    print()

    # ---- Step 5: Role-Based ----
    print("=" * 70)
    print("[5] ROLE-BASED PATTERN")
    print("=" * 70)

    role_template = templates["role_based_expert"]
    rendered_role = engine.render(
        role_template,
        persona="Dr. Sarah Chen",
        expertise_area="nutritional biochemistry",
        audience="general readers interested in healthy eating",
        task="Explain the difference between simple and complex carbohydrates, and recommend daily intake guidelines.",
    )
    print("Rendered Role-Based prompt:")
    print(rendered_role)
    print()

    # ---- Step 6: Structured Output ----
    print("=" * 70)
    print("[6] STRUCTURED OUTPUT PATTERN")
    print("=" * 70)

    so_template = templates["structured_output_entity"]
    rendered_so = engine.render(
        so_template,
        document=(
            "Apple Inc. was founded by Steve Jobs and Steve Wozniak in Cupertino, California. "
            "Tim Cook is the current CEO. The company released the iPhone in 2007 and "
            "has its headquarters at Apple Park."
        ),
    )
    print("Rendered Structured Output prompt:")
    print(rendered_so)
    print()

    # ---- Step 7: Error Handling ----
    print("=" * 70)
    print("[7] ERROR HANDLING - MISSING VARIABLE")
    print("=" * 70)

    try:
        engine.render(zs_template, article="Some article text")
    except MissingVariableError as e:
        print(f"Caught expected error: {e}")
    print()

    # ---- Step 8: Prompt Chaining ----
    print("=" * 70)
    print("[8] PROMPT CHAINING")
    print("=" * 70)

    chain = PromptChain(engine)
    chain_templates = [
        templates["zero_shot_summarize"],
        templates["chain_of_thought_reasoning"],
    ]
    outputs = chain.execute(
        chain_templates,
        {
            "article": (
                "Renewable energy sources such as solar and wind power are becoming increasingly "
                "cost-effective. Many countries are setting ambitious targets to reduce carbon "
                "emissions. Technological advancements in battery storage are addressing the "
                "intermittency problem, making clean energy more reliable than ever."
            ),
            "max_words": 40,
            "question": "What are the key factors driving renewable energy adoption?",
        },
    )
    print(f"Chain executed {len(outputs)} steps.")
    for i, output in enumerate(outputs):
        print(f"\n--- Chain Step {i + 1} Output ---")
        print(output)

    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETE")
    print("=" * 70)


if __name__ == "__main__":
    main()
