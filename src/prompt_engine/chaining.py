from typing import Callable, Dict, List, Optional

from .engine import RenderEngine
from .schema import PromptTemplate


class PromptChain:
    def __init__(self, engine: RenderEngine, llm_simulator: Optional[Callable[[str], str]] = None):
        self.engine = engine
        self.llm_simulator = llm_simulator or (lambda prompt: f"[Simulated response to: '{prompt[:60]}...']")

    def execute(self, templates: List[PromptTemplate], initial_inputs: Dict[str, object]) -> List[str]:
        state = dict(initial_inputs)
        outputs = []

        for step_index, template in enumerate(templates):
            rendered = self.engine.render(template, **state)
            outputs.append(rendered)

            simulated_response = self.llm_simulator(rendered)
            state[f"step_{step_index}_output"] = simulated_response

            for key in template.input_variables:
                if key not in initial_inputs and not key.startswith("step_"):
                    state[key] = simulated_response

        return outputs
