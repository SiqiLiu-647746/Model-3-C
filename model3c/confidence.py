"""
Model 3-C Confidence Evaluation

Evaluate robustness of model output
"""


def calculate_confidence(
    c_range,
    ranking_stability
):


    if (
        ranking_stability >= 0.8
        and
        c_range <= 0.3
    ):

        return "high"



    elif (
        ranking_stability >=0.5
        or
        c_range <=0.5
    ):

        return "medium"



    else:

        return "low"