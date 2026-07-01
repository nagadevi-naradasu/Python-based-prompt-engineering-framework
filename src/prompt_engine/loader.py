import json
import logging
from pathlib import Path
from typing import Dict

import yaml

from .schema import PromptTemplate

logger = logging.getLogger(__name__)


class TemplateLoader:
    def __init__(self, directory: str):
        self.directory = Path(directory)
        self._templates: Dict[str, PromptTemplate] = {}

    def load_all(self) -> Dict[str, PromptTemplate]:
        if not self.directory.exists():
            logger.warning(f"Template directory '{self.directory}' does not exist")
            return {}

        for file_path in sorted(self.directory.iterdir()):
            if file_path.suffix.lower() in (".yaml", ".yml"):
                self._load_yaml(file_path)
            elif file_path.suffix.lower() == ".json":
                self._load_json(file_path)

        return self._templates

    def _load_yaml(self, file_path: Path) -> None:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            self._process_data(data, file_path)
        except yaml.YAMLError as e:
            logger.warning(f"Invalid YAML in '{file_path}': {e}")
        except Exception as e:
            logger.warning(f"Failed to load '{file_path}': {e}")

    def _load_json(self, file_path: Path) -> None:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            self._process_data(data, file_path)
        except json.JSONDecodeError as e:
            logger.warning(f"Invalid JSON in '{file_path}': {e}")
        except Exception as e:
            logger.warning(f"Failed to load '{file_path}': {e}")

    def _process_data(self, data, file_path: Path) -> None:
        if isinstance(data, list):
            for item in data:
                self._validate_and_store(item, file_path)
        elif isinstance(data, dict):
            self._validate_and_store(data, file_path)
        else:
            logger.warning(
                f"Unexpected data type in '{file_path}': expected dict or list, got {type(data).__name__}"
            )

    def _validate_and_store(self, data: dict, file_path: Path) -> None:
        try:
            template = PromptTemplate(**data)
            if template.name in self._templates:
                logger.warning(
                    f"Duplicate template name '{template.name}' in '{file_path}'; overwriting previous entry"
                )
            self._templates[template.name] = template
            logger.info(f"Loaded template '{template.name}' from '{file_path}'")
        except Exception as e:
            logger.warning(f"Validation failed for '{file_path}': {e}")

    def get(self, name: str) -> PromptTemplate:
        if name not in self._templates:
            raise KeyError(f"Template '{name}' not found in loaded templates")
        return self._templates[name]
