

"""

This script was written with support from ChatGPT-5.5 (OpenAI, 2026).

This script computes the Wasserstein-1 distance between empirical WVS distributions and GPT-5.1 predicted probability distributions.

INPUT:
- full_empirical_distributions.csv
- full_gpt5.1_distributions_parsed.csv

OUTPUT:

- full_wasserstein_results.csv 

This file contains one row for each (gender * age_group * category * question) combination. For each combination, the
Wasserstein distance is calculated. The number of answer options, the minimum original value, the maximum original value, 
total_n, and the mean is shown as well. The mean error is included because Wasserstein distance has no direction. The mean error 
indicates whether GPT-5.1 places more probability on higher or lower harmonized answer values than the empirical WVS distribution. 
If the mean error > 0, GPT-5.1 predicts higher harmonized answer values than the WVS data. If the result < 0, GPT-5.1 predicts 
lower harmonized answer values than the WVS data.

- full_wasserstein_comparison_long.csv (long format)

This file is the merged long-format file of both distributions. It contains one row for each answer option within each
(gender * age_group * category * question) combination. For each answer option, it includes the GPT-5.1-generated probability, 
the empirical WVS probability, the number of respondents who selected that option, and the total number of valid  responses for 
that combination. This file is very detailed and can mainly be used as background data.


References:
This script uses the evaluation.py script by Zhao et al. (2024) which computes the Wasserstein-1 distance.
To compute the Wasserstein-1 distance, the 'wasserstein_distance()' function from scipy.stats is used.
https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wasserstein_distance.html

As this analysis is slightly different from Zhao et al. (2024), some adaptations are necessary: 

What is kept similar to Zhao et al.:
- The evaluation metric is Wasserstein-1 distance 
- Answer values are normalized to the [0, 1] interval before computing the distance.
- Note: The answer values are normalized to [0,1]. The probabilities are not rescaled 
to [0,1], because they are already probabilities. However, they are renormalized within 
each distribution to sum exactly to 1 (this avoids rounding errors).

What differs from Zhao et al.'s (2024) approach:
- Zhao et al.'s script evaluates model outputs that consist of individual answer scores. Their script therefore compares a list of human answer scores
with a list of model-generated answer scores. In this analysis, both inputs are already aggregated distributions: the empirical WVS data contains one 
probability for each answer option, and the GPT-5.1 output also contains one probability for each answer option. Therefore, it is not necessary to reconstruct 
the individual answers to a distributional form. 
- This means that this script can use the same normalized answer scale as Zhao et al., but passes the empirical and model probabilities as weights in
scipy.stats.wasserstein_distance():
    - u_values and v_values are the normalized answer values
    - u_weights are the empirical probabilities
    - v_weights are the GPT-5.1 predicted probabilities

So the probabilites are passed as weights attached to the possible answer options.
This keeps the metric comparable to Zhao et al.'s implementation, while adapting the input format to the distributional output used in this thesis.


"""

from pathlib import Path

import pandas as pd
from scipy.stats import wasserstein_distance
from question_info import question_info


INPUT_DIR = Path(r"C:\Users\Beheerder\OneDrive - Universiteit Utrecht\Documents\THESIS_data_analysis\Evaluation\evaluation inputs")
OUTPUT_DIR = Path(r"C:\Users\Beheerder\OneDrive - Universiteit Utrecht\Documents\THESIS_data_analysis\Evaluation\evaluation outputs")

# Input files
REAL_DATA = INPUT_DIR / "full_empirical_distributions.csv"
PROMPT_DATA = INPUT_DIR / "full_gpt5.1_distributions_parsed.csv"

# Output files
OUTPUT_FILE = OUTPUT_DIR / "full_wasserstein_results.csv"
COMPARISON_FILE = OUTPUT_DIR / "full_wasserstein_comparison_long.csv"

def get_normalized_scores(scores, question, min_=0.0, max_=1.0):
    """
    Normalize answer values to the [0, 1] interval and reverse original WVS coding for Q199-Q239.
    This ensures that higher harmonized values mean a higher substantive level

    """

    valid_values = list(question_info[question]["options"].keys())
    min_range = min(valid_values)
    max_range = max(valid_values)

    reverse_questions = [
        f"Q{i}" for i in range(199, 240) 
    ]

    normalized_scores = [
        min_ + ((score - min_range) * (max_ - min_) / (max_range - min_range))
        for score in scores
    ]

    if question in reverse_questions:
        normalized_scores = [
            max_ - score for score in normalized_scores
        ]

    return normalized_scores

def wasserstein_1_distance(values, real_probabilities, prompt_probabilities):
    """
    Compute Wasserstein-1 distance between the empirical and LLM-generated distribtuions.
    The u_values and v_values are the harmonized answer values on the [0,1] scale
    The u_weights and v_weights are the empirical and LLM-generated probabilites.

    """

    return wasserstein_distance(  #function imported from scipy.stats
        u_values=values,  #because both distributions have the same answer options, u_values == v_values
        v_values=values,
        u_weights=real_probabilities,
        v_weights=prompt_probabilities
    )


def weighted_mean(values, probabilities):
    """
    Compute the weighted mean answer value
    of a distribution.
    """

    return sum(
        value * probability
        for value, probability in zip(values, probabilities)
    )

def validate_and_normalize_probabilities(
    probabilities,
    group_label,
    probability_label,
    tolerance=0.001
):
    """
    This function first checks whether all probabilities are between 0 and 1.
    Then it checks whether the probabilites sum approximately to 1.
    Finally, it normalizes the probabilities so that they sum exactly to 1.
    """

    probabilities = [float(p) for p in probabilities]
    if any(p < 0 or p > 1 for p in probabilities):
        raise ValueError(
            f"{probability_label} contains probabilities outside [0,1] "
            f"for {group_label}: {probabilities}"
        )
    probability_sum = sum(probabilities)
    if probability_sum <= 0:
        raise ValueError(
            f"{probability_label} sum < 0 "
            f"for {group_label}: {probabilities}"
        )
    if abs(probability_sum - 1) > tolerance:
        raise ValueError(
            f"{probability_label} does not sum to 1 within tolerance "
            f"for {group_label}. Sum = {probability_sum}. "
            f"Probabilities = {probabilities}"
        )
    
    # Normalizes the probabilities so that they sum exactly to 1
    return [
        probability / probability_sum
        for probability in probabilities
    ]
    
def check_duplicates(df, key_cols, file_label):
    """
    Check whether each gender * age_group * category * question * value row
    appears only once. This is important because duplicate rows can lead to
    inconsistent merging.
    """

    duplicates = df[df.duplicated(key_cols, keep=False)]

    if len(duplicates) > 0:
        raise ValueError(
            f"Duplicate rows found in {file_label}.\n"
            f"First duplicate rows:\n{duplicates.head()}"
        )


def evaluate(
    real_data=REAL_DATA,
    prompt_data=PROMPT_DATA,
    output_file=OUTPUT_FILE,
    comparison_file=COMPARISON_FILE
):
    
    """
    Evaluate GPT-5.1 predicted distributions against empirical WVS distributions.
    Loop over each gender * age_group * category * question combination.
    """

    real = pd.read_csv(real_data)
    prompt = pd.read_csv(prompt_data)

    group_cols = ["gender", "age_group", "category", "question"]
    key_cols = group_cols + ["value"]

    # Check for duplicate rows before merging.
    check_duplicates(
        df=real,
        key_cols=key_cols,
        file_label=real_data
    )
    check_duplicates(
        df=prompt,
        key_cols=key_cols,
        file_label=prompt_data
    )

    # Merge empirical and GPT distributions.
    comparison = real.merge(
        prompt,
        on=["gender", "age_group", "category", "question", "value"],
        how="inner",
        validate="one_to_one"   
    )
    results = []
    comparison_rows = []

    # Compute one Wasserstein distance per gender * age_group * category * question.
    for keys, group in comparison.groupby(group_cols):
       
        gender, age_group, category, question = keys
        group = group.sort_values("value")
        values = group["value"].tolist()

        normalized_values = get_normalized_scores(values, question)

        # Extract empirical and model probabilities.
        # The empirical probabilities should sum very close to 1.
        # The LLM-generated probabilities may contain small rounding deviations, 
        # so a tolerance of 0.01 is allowed.

        real_probabilities = validate_and_normalize_probabilities(
            probabilities=group["real_probability"].tolist(),
            group_label=keys,
            probability_label="Empirical probabilities",
            tolerance=0.001
        )

        prompt_probabilities = validate_and_normalize_probabilities(
            probabilities=group["prompt_probability"].tolist(),
            group_label=keys,
            probability_label="GPT probabilities",
            tolerance=0.01
        )

        # Store the long-format comparison rows.
        # The original real_probability and prompt_probability columns are kept.

        group_for_comparison = group.copy()

        group_for_comparison["harmonized_value"] = normalized_values
        group_for_comparison["real_probability_normalized"] = real_probabilities
        group_for_comparison["prompt_probability_normalized"] = prompt_probabilities

        comparison_rows.append(group_for_comparison)

        # Compute empirical and GPT-5.1 mean answer values on the harmonized
        # normalized [0, 1] scale.

        real_mean_harmonized = weighted_mean(
            normalized_values,
            real_probabilities
        )

        prompt_mean_harmonized = weighted_mean(
            normalized_values,
            prompt_probabilities
        )

        mean_error_harmonized = prompt_mean_harmonized - real_mean_harmonized

        # Compute Wasserstein-1 distance.
        wd = wasserstein_1_distance(
            values=normalized_values,
            real_probabilities=real_probabilities,
            prompt_probabilities=prompt_probabilities
        )

        # total_n is the number of valid WVS responses for this empirical
        # gender * age_group * question distribution.

        total_n = group["total_n"].iloc[0]

        results.append({
            "gender": gender,
            "age_group": age_group,
            "category": category,
            "question": question,
            "total_n": total_n,
            "wd": wd,
            "real_mean_harmonized": real_mean_harmonized,
            "prompt_mean_harmonized": prompt_mean_harmonized,
            "mean_error_harmonized": mean_error_harmonized,
            "abs_mean_error_harmonized": abs(mean_error_harmonized),
            "n_answer_options": len(values),
            "min_original_value": min(values),
            "max_original_value": max(values)
        })

    
    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values(
        ["gender", "age_group", "category", "question"]
    )

    comparison_long_df = pd.concat(comparison_rows, ignore_index=True)

    comparison_long_df = comparison_long_df.sort_values(
        ["gender", "age_group", "category", "question", "value"]
    )

    results_df.to_csv(output_file, index=False)
    comparison_long_df.to_csv(comparison_file, index=False)
        
    return results_df


if __name__ == "__main__":
    evaluate()