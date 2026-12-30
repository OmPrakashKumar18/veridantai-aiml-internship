import json
import re
from functools import lru_cache
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
SKILLS_FILE = BASE_DIR / "data" / "skills.json"


# Load skill taxonomy once
@lru_cache(maxsize=1)
def load_skill_definitions():
    with open(SKILLS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    skills = data.get("skills", [])

    if not skills:
        raise ValueError("Skill taxonomy is empty.")

    return skills


# Create regex patterns for skill matching
def build_pattern(phrase, skill_name):

    # Special handling for standalone C
    if phrase == "C" and skill_name == "C":
        return re.compile(
            r"(?<![A-Za-z0-9_+#])C(?![A-Za-z0-9_+#])",
            re.IGNORECASE
        )

    # Special handling for standalone R
    if phrase == "R" and skill_name == "R":
        return re.compile(
            r"(?<![A-Za-z0-9_])R(?![A-Za-z0-9_&])",
            re.IGNORECASE
        )

    # General boundary-aware matching
    escaped = r"\s+".join(
        re.escape(part) for part in phrase.split()
    )

    return re.compile(
        rf"(?<![A-Za-z0-9_]){escaped}(?![A-Za-z0-9_])",
        re.IGNORECASE
    )


# Check context for ambiguous programming languages
def has_language_context(text, match):

    prefix = text[max(0, match.start() - 60):match.start()]
    suffix = text[match.end():match.end() + 35]

    context_markers = re.compile(
        r"\b(programming|languages?|coding|developer|development|"
        r"skills|technologies|tech stack|proficient in|experienced in|"
        r"knowledge of|familiar with|expertise in|worked with|"
        r"written in|coded in|programming in|using)\b",
        re.IGNORECASE
    )

    if context_markers.search(prefix):
        return True

    if re.match(
        r"\s*(language|programming|developer|development)\b",
        suffix,
        re.IGNORECASE
    ):
        return True

    nearby_text = prefix + " " + suffix

    other_languages = re.compile(
        r"\b(Python|Java|JavaScript|TypeScript|SQL|"
        r"C\+\+|C#|Rust|Swift)\b",
        re.IGNORECASE
    )

    if (
        other_languages.search(nearby_text)
        and re.search(r",|/|\band\b", nearby_text, re.IGNORECASE)
    ):
        return True

    return False


# Compile all taxonomy patterns once
@lru_cache(maxsize=1)
def get_compiled_patterns():

    compiled_patterns = []

    for skill in load_skill_definitions():

        skill_name = skill["name"]

        phrases = [skill_name] + skill.get("aliases", [])

        for phrase in phrases:

            pattern = build_pattern(phrase, skill_name)

            compiled_patterns.append(
                (skill_name, phrase, pattern)
            )

    # Match longer phrases before shorter phrases
    compiled_patterns.sort(
        key=lambda item: len(item[1]),
        reverse=True
    )

    return compiled_patterns

# Main skill extraction function
def extract_skills(text):

    if not isinstance(text, str) or not text.strip():
        return []

    matched_skills = set()

    for skill_name, phrase, pattern in get_compiled_patterns():

        matches = pattern.finditer(text)

        for match in matches:

            # Avoid detecting ML separately inside ML Pipelines
            if skill_name == "Machine Learning" and phrase == "ML":

                suffix = text[match.end():match.end() + 20]

                if re.match(
                    r"\s+pipelines?\b",
                    suffix,
                    re.IGNORECASE
                ):
                    continue

            # Avoid extracting Machine Learning from a job title
            if skill_name == "Machine Learning" and phrase == "Machine Learning":

                suffix = text[match.end():match.end() + 20]

                if re.match(r"\s+Engineer\b", suffix, re.IGNORECASE):
                    continue

            # Avoid extracting Classification separately
            # when it is part of Image Classification
            if skill_name == "Classification" and phrase == "Classification":

                prefix = text[max(0, match.start() - 15):match.start()]

                if re.search(r"\bImage\s+$", prefix, re.IGNORECASE):
                    continue

            # Prevent C from matching inside C Sharp or C-Sharp
            if skill_name == "C" and phrase == "C":

                suffix = text[match.end():match.end() + 15]

                if re.match(
                    r"\s*(?:sharp\b|-sharp\b)",
                    suffix,
                    re.IGNORECASE
                ):
                    continue

            # C, R and Go require contextual evidence
            if skill_name in {"C", "R", "Go"} and phrase == skill_name:

                if not has_language_context(text, match):
                    continue

            matched_skills.add(skill_name)
            break

    # Return canonical names in taxonomy order
    return [
        skill["name"]
        for skill in load_skill_definitions()
        if skill["name"] in matched_skills
    ]