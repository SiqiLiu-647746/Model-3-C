from archive.ranking import rank_units



def main():


    units=[

        {
        "unit_id":1,
        "Q":0.26,
        "S_structure":0.8,
        "S_evolution":0.6
        },


        {
        "unit_id":2,
        "Q":0.18,
        "S_structure":0.5,
        "S_evolution":0.2
        },


        {
        "unit_id":3,
        "Q":0.30,
        "S_structure":0.9,
        "S_evolution":0.8
        }

    ]



    result = rank_units(
        units
    )


    print(
        result
    )



if __name__=="__main__":
    main()