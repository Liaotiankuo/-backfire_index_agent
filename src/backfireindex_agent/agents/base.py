from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAgent(ABC):
    def __init__(self, config: Dict[str, Any] | None = None):
        self.config = config or {}

    @abstractmethod
    def run(self, input_data: Any) -> Any:
        """Run the agent with input data and return structured output."""
        raise NotImplementedError
