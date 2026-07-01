class MissingVariableError(Exception):
    def __init__(self, variable_name: str, template_name: str):
        self.variable_name = variable_name
        self.template_name = template_name
        super().__init__(f"Template '{template_name}' requires variable '{variable_name}' which was not provided")
