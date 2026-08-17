"""
Model 3-C Competition Risk Module

Estimate translation stall / off-path competition risk
"""


import math

from config import K_AGG



def calculate_risk(
    delta_t: float,
    k_agg: float = K_AGG
):
    """
    Calculate competition/stall risk.

    Formula:

    R = 1 - exp(-k_agg * delta_t)


    Parameters
    ----------
    delta_t:
        Translation accommodation time


    k_agg:
        Competition coefficient


    Returns
    -------
    R:
        risk score [0,1]

    """


    R = 1 - math.exp(
        -k_agg * delta_t
    )


    return R