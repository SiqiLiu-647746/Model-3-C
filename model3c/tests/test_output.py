from output import generate_report



def main():


    units=[


        {

        "unit_id":1,

        "CO":0.25,

        "kf":0.08825,

        "Q_baseline":0.1618,

        "Q_slow":0.2643,

        "B":0.1025,

        "R":0.1813,

        "decision":
        "slow_down"

        }


    ]



    report = generate_report(

        units,

        C_global=0.258006,

        C_range=0.262883,

        ranking_stability=1.0,

        confidence="high"

    )



    print(report)



if __name__=="__main__":

    main()