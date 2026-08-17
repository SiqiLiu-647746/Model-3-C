from confidence import calculate_confidence



def main():


    c_range = 0.262883


    ranking_stability = 1.0



    confidence = calculate_confidence(

        c_range,

        ranking_stability

    )



    print(
        "C_range:",
        c_range
    )


    print(
        "ranking_stability:",
        ranking_stability
    )


    print(
        "confidence:",
        confidence
    )



if __name__=="__main__":
    main()