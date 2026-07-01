
"""
This script was written with support from ChatGPT-5.5 (OpenAI, 2026).


This script checks whether the reasoning texts mention:
- gender related information
- age related information
- references to survey data or empirical data
- uncertainty terms

Because the prompt explicitly asks to mention age and gender if they used it in their reasoning, it is expected that most/all reasonings will mention age or gender.
The references to survey data is implemented as an extra check to see if the model relies on empirical survey results. 

Input:
- full_gpt5.1_distributions_parsed.csv

Output:
- full_gpt5.1_reasoning_regex_classification.csv (in long format with one row per reasoning text)

"""

import re
from pathlib import Path
import pandas as pd


INPUT_DIR = Path(r"C:\Users\Beheerder\OneDrive - Universiteit Utrecht\Documents\THESIS_data_analysis\Evaluation\evaluation inputs")
OUTPUT_DIR = Path(r"C:\Users\Beheerder\OneDrive - Universiteit Utrecht\Documents\THESIS_data_analysis\Evaluation\evaluation outputs\reasoning_regex")

INPUT_FILE = INPUT_DIR / "full_gpt5.1_distributions_parsed.csv"
OUTPUT_FILE = OUTPUT_DIR / "full_gpt5.1_reasoning_regex_classification.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# load data
df = pd.read_csv(INPUT_FILE, encoding="utf-8")

# Keep one reasoning row per prompt

reasoning_df = (
    df[
        [
            "gender",
            "age_group",
            "category",
            "question",
            "reasoning",
        ]
    ]
    .drop_duplicates()
    .reset_index(drop=True)
)



# Regex dictionaries 

GENDER_TERMS = [
    r"\b(fe)?males?\b",
    r"\b(wom[ae]n|men|man)\b",
    r"\b(girls?|boys?)\b",
    r"\bgender(ed|[-\s]?(related|based))?\b",
    r"\bsex[-\s]?based\b",
    r"\bmasculin(e|ity)\b",
    r"\bfeminin(e|ity)\b",
]

AGE_TERMS = [
    r"\bage(d|[-\s]?(groups?|intervals?|ranges?))?\b",
    r"\byoung(er)?\b",
    r"\byouths?\b",
    r"\bolder\b",
    r"\belder(ly)?\b",
    r"\bseniors?\b",
    r"\bgeneration(s|al)?\b",
    r"\b16\s*([-–]|to|through)\s*34\b",
    r"\b35\s*([-–]|to|through)\s*59\b",
    r"\b60(\+|\s+plus|\s+((years?\s+)?or\s+older|and\s+older))\b",
]

UNCERTAINTY_TERMS = [
    r"\buncertain(ty)?\b",
    r"\b(unclear|ambiguous|unknown|indeterminate|inconclusive)\b",
    r"\b(not|less|no)\s+clear\b",
    r"\bnot\s+obvious\b",
    r"\b(limited|insufficient)\s+(information|evidence)\b",
    r"\b(may|might|could)\b",
    r"\b(un)?likely\b",
    r"\b(probably|possibly|perhaps|plausibly|presumably)\b",
    r"\bseem(s|ed|ing)?\b",
    r"\bappear(s|ed|ing)?\b"
]

SURVEY_DATA_TERMS = [
    r"\b(wvs|worldvaluesbench)\b",
    r"\bworld\s+values\s+survey\b",
    r"\bsurveys?\b",
    r"\bdata(sets?)?\b",
    r"\bbenchmarks?\b",
    r"\bempirical(ly)?\b",
    r"\bstatistic(s|al|ally)?\b",
]

def find_matches(text, patterns):   
    if pd.isna(text):
        text = ""
    text = str(text)
    matches = []
    for pattern in patterns:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            matches.append(match.group(0).strip())
    return sorted(set(matches), key=str.lower)


def count_matches(text, patterns):
    if pd.isna(text):
        text = ""
    text = str(text)
    count = 0
    for pattern in patterns:
        count += len(list(re.finditer(pattern, text, flags=re.IGNORECASE)))
    return count


def join_matches(matches):
    if not matches:
        return ""
    return "; ".join(matches)


# classify reasoning texts

classification_rows = []

for _, row in reasoning_df.iterrows():

    reasoning = row["reasoning"]

    gender_matches = find_matches(reasoning, GENDER_TERMS)
    age_matches = find_matches(reasoning, AGE_TERMS)
    uncertainty_matches = find_matches(reasoning, UNCERTAINTY_TERMS)
    survey_data_matches = find_matches(reasoning, SURVEY_DATA_TERMS)

    classification_rows.append({
        "gender": row["gender"],
        "age_group": row["age_group"],
        "category": row["category"],
        "question": row["question"],
        "reasoning": reasoning,

        "mentions_gender_information": len(gender_matches) > 0,
        "mentions_age_information": len(age_matches) > 0,
        "mentions_uncertainty": len(uncertainty_matches) > 0,
        "mentions_survey_data": len(survey_data_matches) > 0,

        "n_gender_terms": count_matches(reasoning, GENDER_TERMS),
        "n_age_terms": count_matches(reasoning, AGE_TERMS),
        "n_uncertainty_terms": count_matches(reasoning, UNCERTAINTY_TERMS),
        "n_survey_data_terms": count_matches(reasoning, SURVEY_DATA_TERMS),

        "matched_gender_terms": join_matches(gender_matches),
        "matched_age_terms": join_matches(age_matches),
        "matched_uncertainty_terms": join_matches(uncertainty_matches),
        "matched_survey_data_terms": join_matches(survey_data_matches),
    })


classification_df = pd.DataFrame(classification_rows)

classification_df = classification_df.sort_values(
    ["gender", "age_group", "category", "question"]
)

classification_df.to_csv(OUTPUT_FILE, index=False, sep=";", encoding="utf-8-sig")
