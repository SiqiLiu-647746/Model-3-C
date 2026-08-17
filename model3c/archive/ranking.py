"""
Model 3-C Ranking Stability

Rank structural units based on
weighted folding contribution
"""


def calculate_unit_weight(
    S_structure,
    S_evolution,
    eta=0.5
):

    return (
        S_structure *
        (
            1 + eta*S_evolution
        )
    )



def calculate_unit_score(
    Q,
    S_structure,
    S_evolution
):

    w = calculate_unit_weight(
        S_structure,
        S_evolution
    )

    return w * Q



def rank_units(
    units
):

    """
    units:

    [
      {
       "unit_id":1,
       "Q":0.2,
       "S_structure":0.8,
       "S_evolution":0.5
      }
    ]

    """

    def extract_rank_ids(
            ranked_units
    ):
        return [
            x["unit_id"]
            for x in ranked_units
        ]
    scored_units=[]


    for unit in units:


        score = calculate_unit_score(
            unit["Q"],
            unit["S_structure"],
            unit["S_evolution"]
        )


        scored_units.append(

            {
            "unit_id":unit["unit_id"],
            "score":score
            }

        )


    ranked = sorted(
        scored_units,
        key=lambda x:x["score"],
        reverse=True
    )


    return ranked