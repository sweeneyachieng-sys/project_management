import utils


def test_utils_exports_storage_functions():
    assert utils.__all__ == ["load_data", "save_data"]
    assert callable(utils.load_data)
    assert callable(utils.save_data)
