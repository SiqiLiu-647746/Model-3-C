"""
Model 3-C Folding Kinetics Module

Calculate folding rate kf
"""


import math

from config import (
    K_BASE,
    BETA
)



def calculate_kf(
    contact_order: float,
    k_base: float = K_BASE,
    beta: float = BETA
):
    """
    Calculate folding rate.

    Parameters
    ----------
    contact_order:
        Structural unit contact order.

    k_base:
        Maximum folding rate.

    beta:
        CO sensitivity coefficient.


    Returns
    -------
    kf : float
        folding rate (s^-1)

    """

    kf = k_base * math.exp(
        -beta * contact_order
    )

    return kf