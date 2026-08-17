from risk import calculate_risk



def main():

    times = [
        0.5,
        2,
        5,
        10,
        20
    ]


    for t in times:

        R = calculate_risk(t)

        print(
            f"dt={t}s  risk={R:.5f}"
        )


if __name__ == "__main__":
    main()