import json
from pathlib import Path
from typing import Any, Dict

from ..schemas.video import DebunkingVideoSample
from .base import BaseAgent


class DataCollectorAgent(BaseAgent):
    def run(self, input_data: Any) -> DebunkingVideoSample:
        if isinstance(input_data, (str, Path)):
            path = Path(input_data)
            with path.open("r", encoding="utf-8") as handle:
                raw = json.load(handle)
            return DebunkingVideoSample.parse_obj(raw)

        if isinstance(input_data, dict):
            return DebunkingVideoSample.parse_obj(input_data)

        raise TypeError("DataCollectorAgent expects a file path or dict input.")
