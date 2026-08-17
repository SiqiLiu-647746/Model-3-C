"""
Model 3-C Native Folding Opportunity

Calculate Q_native
"""


import math


from config import (
    K_AGG,
    T_SAFE
)



def calculate_Q(
    kf: float,
    delta_t: float,
    k_agg: float = K_AGG,
    t_safe: float = T_SAFE
):
    """
    Calculate native folding opportunity.

    Parameters
    ----------
    kf:
        Folding rate

    delta_t:
        Translation accommodation time


    Returns
    -------
    Q_native
    """


    # folding gain
    folding_gain = (
        1 -
        math.exp(
            -kf * delta_t
        )
    )


    # competition penalty

    excess_time = max(
        0,
        delta_t - t_safe
    )


    competition_penalty = math.exp(
        -k_agg * excess_time
    )


    Q = (
        folding_gain *
        competition_penalty
    )


    return Q