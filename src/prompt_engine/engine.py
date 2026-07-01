from jinja2 import Environment, StrictUndefined

from .exceptions import MissingVariableError
from .schema import PromptTemplate


class RenderEngine:
    def __init__(self):
        self.env = Environment(undefined=StrictUndefined, autoescape=False)

    def render(self, template: PromptTemplate, **kwargs) -> str:
        missing = [var for var in template.input_variables if var not in kwargs]
        if missing:
            raise MissingVariableError(missing[0], template.name)

        jinja_template = self.env.from_string(template.template)
        return jinja_template.render(**kwargs)
