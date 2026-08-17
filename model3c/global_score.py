"""
Model 3-C Global Compatibility Score

Combine multiple structural units
into protein-level score
"""


import math



EPSILON = 1e-8



def calculate_weight(
    S_structure,
    S_evolution,
    eta=0.5
):

    if S_structure is None:
        S_structure = 0


    if S_evolution is None:
        S_evolution = 0


    weight = (
        S_structure *
        (1 + eta * S_evolution)
    )


    return weight


    if S_evolution is None:

        S_evolution = 0


    weight = S_structure * (
        1 + eta*S_evolution
    )


    return weight
    """
    Calculate structural unit importance weight

    w = S_structure * (1 + eta*S_evolution)

    """






def calculate_C_global(
    units
):
    """
    Calculate global compatibility score


    units:

    [
      {
       "Q":0.25,
       "S_structure":0.8,
       "S_evolution":0.5
      }
    ]


    """

    weighted_log_sum = 0

    weight_sum = 0



    for unit in units:


        Q = unit["Q"]


        weight = calculate_weight(
            unit["S_structure"],
            unit["S_evolution"]
        )


        weighted_log_sum += (
            weight *
            math.log(Q + EPSILON)
        )


        weight_sum += weight



    C_global = math.exp(
        weighted_log_sum /
        weight_sum
    )


    return C_global