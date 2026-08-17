"""
Model 3-C Full Pipeline Demo

Physical/Kinetic Layer

Input:
Structural Units + translation time

Output:
Decision + Global compatibility + JSON report
"""
import json

from kinetics import calculate_kf
from folding import calculate_Q
from risk import calculate_risk
from decision import evaluate_decision
from global_score import calculate_C_global
from confidence import calculate_confidence
from output import generate_report

from validation import validate_unit


def main():

    print("==============================")
    print("Model 3-C Pipeline")
    print("==============================")


    # =================================
    # 1. Load Model 3-B → Model 3-C handoff
    # =================================
    #
    # Input:
    # b_to_c.json
    #
    # This file already contains:
    # - Model 1.5 structural information
    # - Model 3-B residence-time proxy
    #
    # Therefore C no longer reads
    # A_structure_units.json and B_translation_time.json separately.

    with open(
            "input/b_to_c.json",
            "r",
            encoding="utf-8"
    ) as f:

        BC_data = json.load(f)



    # =================================
    # 2. Convert B→C interface
    #    into Model 3-C internal format
    # =================================


    units_input = []


    for unit in BC_data["units"]:


        # -----------------------------
        # Model 1.5 information
        # -----------------------------

        a = unit["a_unit_verbatim"]


        # -----------------------------
        # Model 3-B information
        # -----------------------------

        # Current primary window:
        # first valid window in B→C handoff
        #
        # Future:
        # can replace with configurable
        # tunnel length / horizon selection


        window = unit["windows"][0]



        converted_unit = {


            "unit_id":
            unit["unit_id"],



            # =========================
            # Structural features
            # =========================


            "CO":
            a["CO"],


            "S_structure":
            a["S_structure"],


            "S_evolution":
            a["S_evolution"],



            # =========================
            # Translation residence proxy
            # =========================
            #
            # B provides:
            # mean_field_residence_proxy
            #
            # Not absolute seconds.
            #
            # Scaling remains identical
            # to previous Model 3-C version.


            "delta_t_baseline":
            window["delta_residence_proxy"] / 100,


            "delta_t_slow":
            window["delta_residence_proxy"] / 80,


            "delta_t_fast":
            window["delta_residence_proxy"] / 120

        }


        units_input.append(converted_unit)



    print("Input conversion completed")



    # =================================
    # 3. Validation
    # =================================


    for unit in units_input:

        validate_unit(unit)


    print("Input validation passed")



    # =================================
    # 4. Model 3-C calculation
    # =================================


    results = []

    global_units = []



    for unit in units_input:


        CO = unit["CO"]



        # -----------------------------
        # Folding kinetics
        # -----------------------------

        kf = calculate_kf(
            CO
        )



        # -----------------------------
        # Folding opportunity
        # -----------------------------

        Q_baseline = calculate_Q(
            kf,
            unit["delta_t_baseline"]
        )


        Q_slow = calculate_Q(
            kf,
            unit["delta_t_slow"]
        )


        Q_fast = calculate_Q(
            kf,
            unit["delta_t_fast"]
        )



        # -----------------------------
        # Risk
        # -----------------------------

        R = calculate_risk(
            unit["delta_t_baseline"]
        )



        # -----------------------------
        # Decision
        # -----------------------------

        decision_result = evaluate_decision(
            kf,
            unit["delta_t_baseline"],
            unit["delta_t_slow"],
            unit["delta_t_fast"]
        )



        results.append(

            {

                "unit_id":
                unit["unit_id"],


                "CO":
                CO,


                "kf":
                kf,


                "Q_baseline":
                Q_baseline,


                "Q_slow":
                Q_slow,


                "Q_fast":
                Q_fast,


                "B":
                decision_result["B"],


                "S":
                decision_result["S"],


                "R":
                R,


                "decision":
                decision_result["decision"]

            }

        )



        global_units.append(

            {

                "Q":
                Q_baseline,


                "S_structure":
                unit["S_structure"],


                "S_evolution":
                unit["S_evolution"]

            }

        )



    # =================================
    # 5. Global score
    # =================================


    C_global = calculate_C_global(
        global_units
    )



    # =================================
    # 6. Confidence
    # =================================


    C_range = 0.262883


    ranking_stability = 1.0



    confidence = calculate_confidence(

        C_range,

        ranking_stability

    )



    # =================================
    # 7. Output
    # =================================


    report = generate_report(

        results,

        C_global,

        C_range,

        ranking_stability,

        confidence

    )



    print()

    print("==============================")
    print("Final Report")
    print("==============================")


    print(report)



if __name__ == "__main__":

    main()