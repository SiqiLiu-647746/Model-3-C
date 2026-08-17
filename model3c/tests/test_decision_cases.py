from kinetics import calculate_kf
from decision import evaluate_decision



def run_case(
    name,
    kf,
    baseline,
    slow,
    fast=None,
    evidence=False
):

    result = evaluate_decision(
        kf=kf,
        baseline_dt=baseline,
        slow_dt=slow,
        fast_dt=fast,
        misfolding_evidence=evidence
    )


    print("===================")
    print(name)
    print("===================")

    for k, v in result.items():
        print(
            f"{k}: {v}"
        )

    print()



def main():


    CO = 0.25

    kf = calculate_kf(CO)



    # Case 1
    # Slow clearly helps

    run_case(
        "Case 1: slow benefit",
        kf,
        baseline=2,
        slow=5
    )



    # Case 2
    # Almost no difference

    run_case(
        "Case 2: keep",
        kf,
        baseline=5,
        slow=5.1
    )



    # Case 3
    # Extreme long translation

    run_case(
        "Case 3: stall risk",
        kf,
        baseline=20,
        slow=25
    )



    # Case 4
    # Fast with evidence

    run_case(
        "Case 4: speed up",
        kf,
        baseline=20,
        slow=20,
        fast=5,
        evidence=True
    )



if __name__ == "__main__":
    main()