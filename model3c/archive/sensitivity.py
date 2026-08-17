"""
Model 3-C Sensitivity Analysis

Test robustness under parameter changes
"""


import math



from global_score import calculate_C_global



from folding import calculate_Q


def calculate_unit_Q(
    CO,
    delta_t,
    k_base_factor=1,
    beta_factor=1,
    k_agg_factor=1,
    tunnel_factor=1
):


    # modified kf

    k_base = 0.1 * k_base_factor

    beta = 0.5 * beta_factor



    kf = (
        k_base *
        math.exp(
            -beta * CO
        )
    )



    # modified aggregation coefficient

    k_agg = 0.1 * k_agg_factor

    delta_t = delta_t * tunnel_factor

    Q = calculate_Q(
        kf,
        delta_t,
        k_agg=k_agg
    )


    return Q





def run_sensitivity():
    scenarios = [

        {
            "name": "L35_kf1_kagg1",
            "tunnel": 1,
            "k_base": 1,
            "beta": 1,
            "k_agg": 1
        },

        {
            "name": "L30_kf1_kagg1",
            "tunnel": 0.8,
            "k_base": 1,
            "beta": 1,
            "k_agg": 1
        },

        {
            "name": "L40_kf1_kagg1",
            "tunnel": 1.2,
            "k_base": 1,
            "beta": 1,
            "k_agg": 1
        },

        {
            "name": "L35_kf0.5_kagg1",
            "tunnel": 1,
            "k_base": 0.5,
            "beta": 1,
            "k_agg": 1
        },

        {
            "name": "L35_kf2_kagg1",
            "tunnel": 1,
            "k_base": 2,
            "beta": 1,
            "k_agg": 1
        },

        {
            "name": "L35_kf1_kagg0.5",
            "tunnel": 1,
            "k_base": 1,
            "beta": 1,
            "k_agg": 0.5
        },

        {
            "name": "L35_kf1_kagg2",
            "tunnel": 1,
            "k_base": 1,
            "beta": 1,
            "k_agg": 2
        },

        {
            "name": "L30_kf0.5_kagg0.5",
            "tunnel": 0.8,
            "k_base": 0.5,
            "beta": 1,
            "k_agg": 0.5
        },

        {
            "name": "L40_kf2_kagg2",
            "tunnel": 1.2,
            "k_base": 2,
            "beta": 1,
            "k_agg": 2
        }

    ]



    base_units = [

        {
            "CO":0.25,
            "delta_t":2,
            "S_structure":0.8,
            "S_evolution":0.6
        },


        {
            "CO":0.35,
            "delta_t":5,
            "S_structure":0.5,
            "S_evolution":0.2
        },


        {
            "CO":0.15,
            "delta_t":3,
            "S_structure":0.9,
            "S_evolution":0.8
        }

    ]



    for s in scenarios:


        units=[]


        for u in base_units:
            Q = calculate_unit_Q(
                u["CO"],
                u["delta_t"],
                s["k_base"],
                s["beta"],
                s["k_agg"],
                s["tunnel"]
            )


            units.append(

                {
                    "Q":Q,
                    "S_structure":u["S_structure"],
                    "S_evolution":u["S_evolution"]
                }

            )



        C = calculate_C_global(
            units
        )


        print(
            s["name"],
            ":",
            C
        )



if __name__=="__main__":

    run_sensitivity()