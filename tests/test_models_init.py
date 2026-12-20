import models


def test_models_exports_expected_classes():
    assert models.__all__ == ["Person", "Project", "Task", "User"]
