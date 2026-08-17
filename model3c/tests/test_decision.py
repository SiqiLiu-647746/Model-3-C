from kinetics import calculate_kf
from decision import evaluate_decision



def main():

    CO = 0.25

    kf = calculate_kf(CO)


    result = evaluate_decision(
        kf=kf,
        baseline_dt=2,
        slow_dt=5,
        fast_dt=1,
        misfolding_evidence=False
    )


    print(result)



if __name__ == "__main__":
    main()