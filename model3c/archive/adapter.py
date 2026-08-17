"""
Model 3-C Input Adapter

Convert upstream Model 3-B output
into internal Model 3-C format.
"""


def convert_B_to_C_units(
        b_records
):

    """
    Input:
        Model 3-B records

    Output:
        Model 3-C internal units
    """


    c_units = []


    for record in b_records:


        unit = {


            # structural information

            "unit_id":
                record["unit_id"],


            "CO":
                record["CO"],



            # from Model 1.5 / Model 2

            "S_structure":
                record.get(
                    "S_structure",
                    0.5
                ),


            "S_evolution":
                record.get(
                    "S_evolution",
                    0.5
                ),



            # translation rhythm

            "delta_t_baseline":
                record["delta_t_baseline"],


            "delta_t_slow":
                record["delta_t_slow"],


            "delta_t_fast":
                record.get(
                    "delta_t_fast",
                    None
                )

        }


        c_units.append(unit)


    return c_units