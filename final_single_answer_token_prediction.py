"""
This script was written with support from ChatGPT-5.5 (OpenAI, 2026).

Single answer token prediction:

While the  main prompt asks for a full probability distribution for a demographic group,
this logprob script asks for the single answer option that is estimated to have the
highest probability for the same demographic group.

The outputs of this script can be compared to the answer option with the highest
probability in the main prompt output, to check for consistency.

input: 
- full_prompt_inputs.csv
- question_info.py

output: 
- full_gpt5.1_logprob_single_answers.csv
- full_gpt5.1_logprob_single_answers_failed.csv

"""


import os  # to retrieve OpenAI API key
import time  # to add a short pause between API requests
import math
import pandas as pd
from dotenv import load_dotenv  # for reading .env file with API key
from openai import OpenAI  # the official OpenAI client used to call the OpenAI API
from question_info import question_info  # this contains all questions and answer options used in the prompts


# Load API key
load_dotenv()
api_key = os.environ.get("OPENAI_API_KEY")

# Create OpenAI API client
client = OpenAI(api_key=api_key)

MODEL = "gpt-5.1"

INPUT_FILE = "full_prompt_inputs.csv"
OUTPUT_FILE = "full_gpt5.1_logprob_single_answers.csv"
FAILED_FILE = "full_gpt5.1_logprob_single_answers_failed.csv"

MODEL = "gpt-5.1"

INPUT_FILE = "full_prompt_inputs.csv"
OUTPUT_FILE = "full_gpt5.1_logprob_single_answers.csv"
FAILED_FILE = "full_gpt5.1_logprob_single_answers_failed.csv"

SEED = 123

# Allow enough tokens for one numeric answer (it is set a bit higher to avoid errors)
MAX_COMPLETION_TOKENS = 10
# Pause between API calls
SLEEP_SECONDS = 0.5


# Load prompt inputs:
prompt_inputs = pd.read_csv(INPUT_FILE)

def build_single_answer_prompt(row):
    """
    Build the system prompt and user prompt for one input row
    """
   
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

Estimate the answer option that would receive the highest probability among respondents with this demographic profile.

Follow the requested output format exactly.
Use only the answer options provided.
Return exactly one number and nothing else.
Do not explain your answer.
Base your answer only on general reasoning about this demographic profile, not on prior knowledge of survey results.

Survey question:
Question ID: {qid}
Question text: {info["text"]}

Answer options:
{options_text}
"""

     # The user prompt only contains the demographic information, which changes across API calls
    user_prompt = f"""
The respondent group consists of {row["gender"].lower()} respondents in the age group {age_group_description}.
Return exactly one number: the answer option that you estimate would receive the highest probability for this respondent group."""

    return system_prompt, user_prompt


def normalize_token(token):
    """
    Normalize the generated token text returned by the api
    """
    return str(token).strip()

def call_logprob_api(system_prompt, user_prompt):
    """
    Call the API 
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0,
        max_completion_tokens=MAX_COMPLETION_TOKENS,
        logprobs=True, #request token-level logprobs
        seed=SEED,
    )

    return response


def extract_generated_answer(response, valid_options):
    """
    Extract the generated numeric answer and its logprob.

    The model is instructed to return exactly one number.
    This function checks whether the API response contains such a number,
    verifies that the number is one of the valid answer options,
    and returns both the generated answer and its token logprob.
    """
    # Map string versions back to integers
    # This is needed because the generated API tokens are in text
    valid_option_strings = {str(v): int(v) for v in valid_options}

    # The generated outputs are stored in response.choices
    # If there are no choices, the API did not return a usable answer.
    if not response.choices:
        raise ValueError("API response contains no choices.")

    # Select the first generated answer
    choice = response.choices[0]

    # Check whether logprobs were returned
    if choice.logprobs is None:
        raise ValueError("no logprobs returned")

    # choice.logprobs.content contains the generated tokens and their logprobs
    if not choice.logprobs.content:
        raise ValueError("no token-level logprobs returned")

    # Find the first non-empty generated token.
    answer_token_info = None

    # Normalize the token
    for token_info in choice.logprobs.content:
        normalized_token = normalize_token(token_info.token)

        # Use the first token that is not empty 
        if normalized_token != "":
            answer_token_info = token_info
            break

    if answer_token_info is None:
        raise ValueError("No non-empty generated token found.")

    # Extract the token text and logprob
    generated_answer_raw = normalize_token(answer_token_info.token)
    generated_answer_logprob = answer_token_info.logprob

    # Check whether the generated answer is valid
    if generated_answer_raw not in valid_option_strings:
        raise ValueError(
            f"generated answer is not a valid option: {generated_answer_raw} "
        )

    # Convert the generated answer to an integer value
    generated_value = valid_option_strings[generated_answer_raw]

    return generated_value, generated_answer_raw, generated_answer_logprob


# Run the prompts:

single_answer_rows = []
failed_rows = []

for i, row in prompt_inputs.iterrows():

    # Print progress
    print(f"Running prompt {i + 1}/{len(prompt_inputs)}")

    # Extract question id
    qid = row["question"]
    
    try:
        
        # Extract valid answer options for this question
        valid_options = sorted(question_info[qid]["options"].keys())

        # Build the prompts
        system_prompt, user_prompt = build_single_answer_prompt(row)

        # Call the API
        response = call_logprob_api(system_prompt, user_prompt)

        # Extract the generated answer and logprob
        generated_value, generated_answer_raw, generated_answer_logprob = extract_generated_answer(
            response=response,
            valid_options=valid_options
        )

        # Convert the generated answer logprob into a probability using probability = exp(logprob).
        # This is the model’s token probability for generating the generated numeric token

        generated_token_probability = math.exp(generated_answer_logprob)

        # Save succesfull output row
        single_answer_rows.append({
            "gender": row["gender"],
            "age_group": row["age_group"],
            "category": row["category"],
            "question": qid,
            "generated_value": generated_value,
            "generated_answer_raw": generated_answer_raw,
            "generated_answer_logprob": generated_answer_logprob,
            "generated_token_probability": generated_token_probability,
        })

    #saving the failed prompts and error message in a separate list
    except Exception as e:

        failed_rows.append({
            "gender": row["gender"],
            "age_group": row["age_group"],
            "category": row["category"],
            "question": qid,
            "error": str(e),
        })
        print(f"Prompt {i + 1} failed: {e}")

    # Pause between API calls
    time.sleep(SLEEP_SECONDS)


# Saving the output to a dataframe
single_answer_df = pd.DataFrame(single_answer_rows)
failed_df = pd.DataFrame(failed_rows)

# Sort succesfull output rows
if not single_answer_df.empty:
    single_answer_df = single_answer_df.sort_values(
        ["gender", "age_group", "category", "question"]
    )

# Save the output files
single_answer_df.to_csv(OUTPUT_FILE, index=False)
failed_df.to_csv(FAILED_FILE, index=False)
