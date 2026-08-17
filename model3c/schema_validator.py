import json
from jsonschema import validate
from jsonschema.exceptions import ValidationError


SCHEMA_PATH = (
    "schemas/model3c_input.schema.json"
)



def load_schema():

    with open(
        SCHEMA_PATH,
        "r"
    ) as f:

        return json.load(f)



def validate_input(data):


    schema = load_schema()


    try:

        validate(
            instance=data,
            schema=schema
        )


    except ValidationError as e:

        raise ValueError(
            "Input validation failed:\n"
            + e.message
        )


    # additional biological checks

    for unit in data["units"]:


        if unit["delta_t_slow"] < unit["delta_t_baseline"]:

            print(
                "Warning: slow scenario time smaller than baseline"
            )


        if unit["delta_t_fast"] > unit["delta_t_baseline"]:

            print(
                "Warning: fast scenario time larger than baseline"
            )


    print(
        "Input validation passed"
    )
