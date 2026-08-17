import json
import os
import subprocess



def test_pipeline():

    subprocess.run(
        [
            "python",
            "main.py"
        ],
        check=True
    )


    assert os.path.exists(
        "output/model3c_report.json"
    )


    with open(
        "output/model3c_report.json"
    ) as f:

        data=json.load(f)



    assert data["model"]=="Model3-C"


    assert len(
        data["units"]
    )>0