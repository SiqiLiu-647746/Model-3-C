"""
Model 3-C Decision Layer

Compare translation strategies
and generate codon-speed recommendation
"""


from folding import calculate_Q
from risk import calculate_risk



def evaluate_decision(
    kf: float,
    baseline_dt: float,
    slow_dt: float,
    fast_dt: float = None,
    misfolding_evidence: bool = False
):
    """
    Evaluate translation strategy.


    Returns
    -------
    dict
        B/S/R and recommendation

    """

    # Calculate Q values

    Q_baseline = calculate_Q(
        kf,
        baseline_dt
    )


    Q_slow = calculate_Q(
        kf,
        slow_dt
    )


    B = Q_slow - Q_baseline



    # fast pathway

    if (
        fast_dt is not None
        and misfolding_evidence
    ):

        Q_fast = calculate_Q(
            kf,
            fast_dt
        )

        S = Q_fast - Q_baseline


    else:

        Q_fast = None

        if fast_dt is not None:

            S = calculate_Q(

                kf,

                fast_dt

            ) - Q_baseline

        else:

            S = None



    # risk

    R = calculate_risk(
        baseline_dt
    )



    # decision

    # 1. 优先判断是否需要加速解除过度停留

    if (
            S is not None
            and S > 0.05
            and R > 0.5
    ):

        decision = "speed_up"


    # 2. 高风险但没有更优路径

    elif R > 0.7:

        decision = "release_stall"


    # 3. 慢化有收益且风险低

    elif (
            B > 0.05
            and R < 0.5
    ):

        decision = "slow_down"


    # 4. 默认

    else:

        decision = "keep"



    return {

        "Q_baseline": Q_baseline,

        "Q_slow": Q_slow,

        "Q_fast": Q_fast,

        "B": B,

        "S": S,

        "R": R,

        "decision": decision

    }