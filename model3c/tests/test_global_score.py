from global_score import calculate_C_global



def main():


    units = [

        {
            "Q":0.26,
            "S_structure":0.8,
            "S_evolution":0.6
        },


        {
            "Q":0.18,
            "S_structure":0.5,
            "S_evolution":0.2
        },


        {
            "Q":0.30,
            "S_structure":0.9,
            "S_evolution":0.8
        }

    ]


    C = calculate_C_global(
        units
    )


    print(
        "C_global =",
        C
    )



if __name__=="__main__":
    main()