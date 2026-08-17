from kinetics import calculate_kf
from folding import calculate_Q


def main():

    CO = 0.25

    kf = calculate_kf(CO)


    print("===================")
    print("Time response test")
    print("===================")

    print(
        f"CO={CO}"
    )

    print(
        f"kf={kf:.5f}"
    )


    times = [
        0.1,
        0.5,
        1,
        2,
        3,
        5,
        10,
        20
    ]


    print("-------------------")


    for t in times:

        Q = calculate_Q(
            kf,
            t
        )

        print(
            f"dt={t:>5}s  Q={Q:.5f}"
        )


if __name__ == "__main__":
    main()