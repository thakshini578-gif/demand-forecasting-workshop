import os
from src.main import main


def test_pipeline_runs_end_to_end():
    main()
    assert os.path.exists("models/random_forest.pkl")
    assert os.path.exists("outputs/predictions.csv")
