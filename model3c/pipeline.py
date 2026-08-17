"""
Model 3-C Pipeline

Function:
    Combine kinetic modules into complete evaluation workflow

Input:
    Structural units + translation time

Output:
    Model3-C report
"""


from kinetics import calculate_kf
from folding import calculate_Q
from risk import calculate_stall_risk
from decision import evaluate_decision
from global_score import calculate_C_global



def evaluate_unit(unit):
    """
    Evaluate one structural unit

    Required input:

    {
        "unit_id":1,
        "CO":0.25,

        "delta_t_baseline":2.0,
        "delta_t_slow":5.0,
        "delta_t_fast":1.0
    }

    """

    unit_id = unit["unit_id"]

    CO = unit["CO"]


    # -----------------------
    # 1. Folding rate
    # -----------------------

    kf = calculate_kf(
        CO
    )


    # -----------------------
    # 2. Q calculation
    # -----------------------

    Q_baseline = calculate_Q(
        kf,
        unit["delta_t_baseline"]
    )


    Q_slow = calculate_Q(
        kf,
        unit["delta_t_slow"]
    )


    Q_fast = None


    if unit.get("delta_t_fast") is not None:

        Q_fast = calculate_Q(
            kf,
            unit["delta_t_fast"]
        )


    # -----------------------
    # 3. Risk
    # -----------------------

    R = calculate_stall_risk(
        unit["delta_t_baseline"]
    )


    # -----------------------
    # 4. Decision
    # -----------------------

    decision_result = evaluate_decision(

        Q_baseline,

        Q_slow,

        Q_fast,

        R

    )


    return {

        "unit_id":unit_id,

        "CO":CO,

        "kf":kf,


        "Q_baseline":Q_baseline,

        "Q_slow":Q_slow,

        "Q_fast":Q_fast,


        "B":decision_result["B"],

        "S":decision_result["S"],

        "R":R,

        "decision":decision_result["decision"]

    }




def run_model3c(units):

    """
    Run complete Model3-C

    units:
        list of structural units

    """

    results=[]


    for unit in units:

        result=evaluate_unit(unit)

        results.append(result)



    # global score

    C_global = calculate_C_global(
        results
    )


    report={

        "model":"Model3-C",

        "version":"V1_uncalibrated",

        "description":
        "Physical/Kinetic Layer for translation rhythm evaluation",


        "units":results,


        "global_score":
        {
            "C_global":C_global
        }

    }


    return report