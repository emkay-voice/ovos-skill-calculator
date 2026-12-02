# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Shared pytest fixtures for the calculator skill test suite."""
import sys
from pathlib import Path
from unittest.mock import MagicMock

import pytest

# the package is installed (pip install -e .), so it imports as it does on a device
import ovos_skill_calculator as _module  # noqa: E402
sys.modules["calculator_skill"] = _module  # the tests' own name for it

Calculator = _module.Calculator


@pytest.fixture
def skill(monkeypatch):
    s = Calculator.__new__(Calculator)
    s.log = MagicMock()
    s.skill_id = "ovos-skill-calculator.test"
    s.status = MagicMock()
    s._bus = MagicMock()
    monkeypatch.setattr(Calculator, "lang", "en-us", raising=False)
    s.res_dir = str(Path(__file__).resolve().parents[1])
    s._lang_resources = {}
    return s
