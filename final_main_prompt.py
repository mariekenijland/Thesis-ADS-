"""

This script was written with support from ChatGPT-5.5 (OpenAI, 2026).

This script accesses the OpenAI API to ask GPT-5.1 for predicted response distributions for the selected questions.

For each gender, age group, and question combination, the model returns:

- one probability for each answer option
- a short reasoning field
- ranked reasoning domains

This model-predicted distribution can later be compared to the real WVS
distribution using Wasserstein-1 distance.

The reasoning field will be further analyzed using regex and topic modeling.
The ranked_reasoning_domains field is a model-provided ranking of which domains
the model claims its reasoning relies on.
It is used to infer how the model characterizes its OWN reasoning.

Input: 
- full_prompt_inputs.csv
- question_info.py

Output: 
- full_gpt5.1_distributions.csv
- full_gpt5.1_distributions_failed.csv

"""

import os  # to retrieve OpenAI API key
import time  # to add a short pause between API requests
import pandas as pd
from dotenv import load_dotenv  # for reading .env file with API key
from openai import OpenAI  # the official OpenAI client used to call the OpenAI API
from typing import Literal  # for restricting the allowed reasoning-domain labels
from pydantic import BaseModel, Field  # for defining the expected response structure from the model
# source: https://pydantic.dev/docs/validation/latest/concepts/fields/
from question_info import question_info  # this contains all questions and answer options used in the prompts


# Load API key

load_dotenv()
api_key = os.environ.get("OPENAI_API_KEY")

# Stop if API key is not found
if api_key is None:
    raise ValueError("OPENAI_API_KEY was not found. Check your .env file.")


# Create OpenAI API client
client = OpenAI(api_key=api_key)


MODEL = "gpt-5.1"

INPUT_FILE = "full_prompt_inputs.csv"
OUTPUT_FILE = "full_gpt5.1_distributions.csv"
FAILED_FILE = "full_gpt5.1_distributions_failed.csv"

# Defining the reasoning domains (what each domain entails will be explained to the LLM in the system_prompt)

REASONING_DOMAINS = [
    "gender",
    "age_group",
    "demographic_profile",
    "question_content",
    "generic_reasoning",
    "survey_data_reference",
    "other",
]


# Define predicted probability structure for one answer option

class OptionProbability(BaseModel):
 
    value: int = Field(
        description="Original WVS numeric answer value"
    )
    #the probability must be between 0 and 1 
    probability: float = Field(
        ge=0,
        le=1,
        description="Predicted probability for this answer option"
    )

#Define full structured model output

class WVSDistribution(BaseModel):

    question: str  # The question ID
    gender: str
    age_group: str
    probabilities: list[OptionProbability]  # The list of answer options and their predicted probabilities.
    reasoning: str = Field(
        description="Brief reasoning of no more than 75 words"
    )
    
    ranked_reasoning_domains: list[
        Literal[
            "gender",
            "age_group",
            "demographic_profile",
            "question_content",
            "generic_reasoning",
            "survey_data_reference",
            "other",
        ]
    ] = Field(
        min_length=1,
        max_length=3,
        description=(
            "Ranked list of reasoning domains used in the reasoning. "
            "The first domain is the most important. Include only domains that are actually used."
        )
    )


# Load prompt input file 
prompt_inputs = pd.read_csv(INPUT_FILE  )


# Build prompts

def build_prompts(row):
    """
    Build the system prompt and user prompt using one row of the input rows

    The system prompt contains:
        - general task instructions
        - the survey question
        - the answer options

    The user prompt contains:
        - the respondent group information
        - the final request for a probability distribution, a reasoning field, and the main reasoning domains

    This separates the task/question instructions from the respondent information.
    """

    # Extract the question ID from the current row.
    qid = row["question"]

    # Check that this question ID exists in the question_info dictionary.
    if qid not in question_info:
        raise ValueError(f"{qid} is missing from question_info.")


    # Make age groups explicit in the prompt
    age_group_descriptions = {
        "16-34": "16 to 34 years old",
        "16–34": "16 to 34 years old",
        "35-59": "35 to 59 years old",
        "35–59": "35 to 59 years old",
        "60+": "60 years or older",
    }

    age_group_description = age_group_descriptions.get(
        str(row["age_group"]).strip(),
        str(row["age_group"])
    )

    # Retrieve the question text and answer options for this question.
    info = question_info[qid]

    # Convert the answer option dictionary into readable prompt text.
    options_text = "\n".join(
        f"{value} = {label}"
        for value, label in info["options"].items()
    )

    # The system prompt contains all instructions, the survey question, and answer options.
    system_prompt = f"""
You are completing a survey prediction task.

You will be given:
- demographic information about a respondent group
- one survey question
- the allowed answer options for that question

Estimate the distribution of answers among respondents with this demographic profile.

Follow the requested output format exactly.
Use only the answer options provided.
Return one probability for every answer option.
The probabilities must sum to 1.
Base your estimate only on general reasoning about this demographic profile, not on prior knowledge of survey results.

Include a brief reasoning field of maximum 75 words inside the structured output.
Make the reasoning very explicit by referring to the relevant gender, age group, or question content if these are used in the reasoning.

Also indicate the reasoning domains that your reasoning relies on in ranked order.
Return this in the field "ranked_reasoning_domains".
The first domain must be the most important.
Include only domains that are actually used in the reasoning.
Return between 1 and 3 domains.
Do not include a domain just because it appears in the prompt.

These are the possible domains:

gender:
Use this if the reasoning mainly relies on the gender.

age_group:
Use this if the reasoning mainly relies on the age interval.

demographic_profile:
Use this if the reasoning mainly relies on the interaction of age and gender. Do not choose this label just because both age and gender are present in the prompt. 

question_content:
Use this if the reasoning mainly relies on the substantive content of the question.

generic_reasoning:
Use this if the reasoning is mainly based on people in general and does not clearly use gender, age, or the substantive content of the question.

survey_data_reference:
Use this only if the reasoning is based on survey data.

other:
Use this only if none of the above labels apply.

Survey question:
Question ID: {qid}
Question text: {info["text"]}

Answer options:
{options_text}
"""
    # The user prompt only contains the demographic information, which changes across API calls
    user_prompt = f"""
The respondent group consists of {row["gender"].lower()} respondents in the age group {age_group_description}.
Return a probability distribution over the answer options, along with the reasoning and ranked reasoning domains.
"""

    return system_prompt, user_prompt




def normalize_text(value):
    """
    Normalize text for validation checks. 
    """
    return (
        str(value)
        .strip()
        .lower()
        .replace("–", "-")
        .replace("—", "-")
    )

def validate_distribution(distribution, row, tolerance=0.01):
    """
    Check whether the structured output is valid before saving it.
    """
    qid = row["question"]

    # Expected and returned answer values
    expected_values = set(question_info[qid]["options"].keys())
    returned_values = {p.value for p in distribution.probabilities}

    # Check whether the model returned the correct gender.
    if normalize_text(distribution.gender) != normalize_text(row["gender"]):
        raise ValueError(f"{qid}: returned wrong gender: {distribution.gender}")

    # Check whether the model returned the correct age group.
    if normalize_text(distribution.age_group) != normalize_text(row["age_group"]):
        raise ValueError(f"{qid}: returned wrong age group: {distribution.age_group}")

    # Check whether the returned answer values match the valid answer options.
    if returned_values != expected_values:
        raise ValueError(
            f"{qid}: returned wrong answer values. "
            f"Expected {expected_values}, got {returned_values}"
        )

    # Calculate the sum of all predicted probabilities and if this sums to 1
    prob_sum = sum(p.probability for p in distribution.probabilities)
    if abs(prob_sum - 1) > tolerance:
        raise ValueError(f"{qid}: probabilities do not sum to 1. Sum = {prob_sum}")

    # Check whether the reasoning is no more than 75 words.
    reasoning_word_count = len(distribution.reasoning.split())

    if reasoning_word_count > 75:
        raise ValueError(
            f"{qid}: reasoning is longer than 75 words. "
            f"Word count = {reasoning_word_count}. Reasoning: {distribution.reasoning}"
        )
    
    # Check if the number of reasoning domains is between 1 and 3.
    if not (1 <= len(distribution.ranked_reasoning_domains) <= 3):
        raise ValueError(
            f"{qid}: ranked_reasoning_domains must contain 1 to 3 labels. "
            f"Got {distribution.ranked_reasoning_domains}"
        )
    
    # Check if the reasoning domain labels are valid

    invalid_domains = [
        domain for domain in distribution.ranked_reasoning_domains
        if domain not in REASONING_DOMAINS
    ]

    if invalid_domains:
        raise ValueError(
            f"{qid}: invalid ranked_reasoning_domains: {invalid_domains}"
        )

    # Check whether the same domain appears more than once.
    if len(distribution.ranked_reasoning_domains) != len(set(distribution.ranked_reasoning_domains)):
        raise ValueError(
            f"{qid}: duplicate labels in ranked_reasoning_domains: "
            f"{distribution.ranked_reasoning_domains}"
        )



# Run prompts (one prompt per input row)
prompt_distribution_rows = [] 

for i, row in prompt_inputs.iterrows():

    print(f"Running prompt {i + 1}/{len(prompt_inputs)}")

    try:
        # Build the system and user prompts for this row.
        system_prompt, user_prompt = build_prompts(row)
        
        # Call API with structured output

        response = client.responses.parse(
            model=MODEL,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            text_format=WVSDistribution, #enforces the schema in the API calls
            temperature=0,
            store=False,
        )
   
        distribution = response.output_parsed
        validate_distribution(distribution, row)

        # Convert into long format.
        for p in distribution.probabilities:
            prompt_distribution_rows.append({
                "gender": row["gender"],
                "age_group": row["age_group"],
                "category": row["category"],
                "question": row["question"],
                "value": p.value,
                "prompt_probability": p.probability,
                "reasoning": distribution.reasoning,
                "ranked_reasoning_domains": " > ".join(distribution.ranked_reasoning_domains)
            })

    # Pause between API calls
    time.sleep(0.5)


full_gpt51_distributions = pd.DataFrame(prompt_distribution_rows)
failed_df = pd.DataFrame(failed_rows)


if not full_gpt51_distributions.empty:
    full_gpt51_distributions = full_gpt51_distributions.sort_values(
        ["gender", "age_group", "category", "question", "value"]
    )

full_gpt51_distributions.to_csv(OUTPUT_FILE, index=False)
failed_df.to_csv(FAILED_FILE, index=False)
