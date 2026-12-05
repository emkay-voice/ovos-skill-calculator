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

"""Tests for the Common Query safety net (handle_common_query) - see
ovos-skill-geometry/ovos-skill-geography's DEVELOPMENT.md for why
this exists (live-tested platform routing gap, not hypothetical)."""


def test_common_query_add(skill):
    assert skill.handle_common_query("what is 5 plus 6", "en-us") == ("11", 0.8)


def test_common_query_add_and_form(skill):
    assert skill.handle_common_query("what is 5 and 6", "en-us") == ("11", 0.8)


def test_common_query_subtract(skill):
    assert skill.handle_common_query("what is 10 minus 4", "en-us") == ("6", 0.8)


def test_common_query_multiply_times(skill):
    assert skill.handle_common_query("what is 5 times 6", "en-us") == ("30", 0.8)


def test_common_query_multiply_multiplied_by(skill):
    assert skill.handle_common_query("what is 5 multiplied by 6", "en-us") == ("30", 0.8)


def test_common_query_divide(skill):
    assert skill.handle_common_query("what is 20 divided by 4", "en-us") == ("5", 0.8)


def test_common_query_divide_by_zero_returns_none(skill):
    assert skill.handle_common_query("what is 10 divided by 0", "en-us") is None


def test_common_query_percentage(skill):
    assert skill.handle_common_query("what is 15 percent of 200", "en-us") == ("30", 0.8)


def test_common_query_square(skill):
    assert skill.handle_common_query("what is 5 squared", "en-us") == ("25", 0.8)


def test_common_query_square_root(skill):
    assert skill.handle_common_query("what is the square root of 144", "en-us") == ("12", 0.8)


def test_common_query_negative_square_root_returns_none(skill):
    assert skill.handle_common_query("what is the square root of -9", "en-us") is None


def test_common_query_unparseable_numbers_returns_none(skill):
    assert skill.handle_common_query("what is banana plus apple", "en-us") is None


def test_common_query_non_matching_phrase_returns_none(skill):
    assert skill.handle_common_query("play some music", "en-us") is None


def test_common_query_whats_contraction_form(skill):
    assert skill.handle_common_query("what's 5 times 6", "en-us") == ("30", 0.8)


def test_common_query_danish(skill):
    assert skill.handle_common_query("hvad er 5 gange 6", "da-dk") == ("30", 0.8)
    assert skill.handle_common_query("hvad er kvadratroden af 144", "da-dk") == ("12", 0.8)


def test_common_query_falls_back_to_english_for_unknown_lang(skill):
    # lang not in CALC_PATTERNS -> falls back to en-us patterns
    assert skill.handle_common_query("what is 5 plus 6", "xx-xx") == ("11", 0.8)


def test_swedish_and_norwegian(skill):
    """Swedish and Norwegian Bokmål (machine translated): digits with a
    decimal comma and spoken numbers, as in Danish."""
    assert skill.handle_common_query("vad är 5 gånger 6", "sv-se") == ("30", 0.8)
    assert skill.handle_common_query("vad är kvadratroten ur 144", "sv-se") == ("12", 0.8)
    assert skill.handle_common_query("vad blir tjugofem minus 3,5", "sv-se") == ("21.5", 0.8)
    assert skill.handle_common_query("hva er 5 ganger 6", "nb-no") == ("30", 0.8)
    assert skill.handle_common_query("hva er kvadratroten av 144", "nb-no") == ("12", 0.8)
    assert skill.handle_common_query("hva er 20 prosent av 150", "nb-no") == ("30", 0.8)
