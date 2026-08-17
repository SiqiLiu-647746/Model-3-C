"""
Model 3-C Output Module

Generate JSON report
"""

import json
import os


def generate_report(
        results,
        C_global,
        C_range,
        ranking_stability,
        confidence
):


    report = {

        "model":
        "Model3-C",


        "version":
        "V1_uncalibrated",


        "description":
        "Physical/Kinetic Layer for translation rhythm evaluation",


        "units":
        results,


        "global_score":
        {
            "C_global":
            C_global
        },


        "validation":
        {
            "C_range":
            C_range,

            "ranking_stability":
            ranking_stability,

            "confidence":
            confidence
        }

    }


    os.makedirs(
        "output",
        exist_ok=True
    )


    with open(
        "output/model3c_report.json",
        "w"
    ) as f:

        json.dump(
            report,
            f,
            indent=4
        )


    return report