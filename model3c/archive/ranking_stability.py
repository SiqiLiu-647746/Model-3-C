from archive.ranking import rank_units



def compare_rankings(
    rank_a,
    rank_b
):

    same = 0

    for a,b in zip(rank_a,rank_b):

        if a==b:
            same +=1


    return same/len(rank_a)





def main():


    scenario1=[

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



    scenario2=[

    {
    "unit_id":1,
    "Q":0.20,
    "S_structure":0.8,
    "S_evolution":0.6
    },

    {
    "unit_id":2,
    "Q":0.10,
    "S_structure":0.5,
    "S_evolution":0.2
    },

    {
    "unit_id":3,
    "Q":0.25,
    "S_structure":0.9,
    "S_evolution":0.8
    }

    ]



    rank1 = [
        x["unit_id"]
        for x in rank_units(scenario1)
    ]


    rank2 = [
        x["unit_id"]
        for x in rank_units(scenario2)
    ]



    print(
        "rank1:",
        rank1
    )


    print(
        "rank2:",
        rank2
    )


    stability = compare_rankings(
        rank1,
        rank2
    )


    print(
        "stability:",
        stability
    )



if __name__=="__main__":
    main()