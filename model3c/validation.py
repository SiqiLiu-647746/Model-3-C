def validate_unit(unit):


    required=[

        "unit_id",
        "CO",
        "S_structure",
        "delta_t_baseline"

    ]


    for key in required:

        if key not in unit:

            raise ValueError(
                f"Missing field:{key}"
            )



    if not isinstance(
        unit["CO"],
        (int,float)
    ):

        raise TypeError(
            "CO must be numeric"
        )


    if unit["CO"]<0 or unit["CO"]>1:

        raise ValueError(
            "CO should be 0-1"
        )


    if unit["delta_t_baseline"]<=0:

        raise ValueError(
            "delta_t must >0"
        )


    return True