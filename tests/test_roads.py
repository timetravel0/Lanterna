from offline_library.roads import compile_map, route
import pytest


def test_oneway(tmp_path):
    a, b, c = (1, 1, 1), (2, 1.01, 1), (3, 1.02, 1)
    compile_map(
        tmp_path,
        [(a, b, True, True, "yes"), (b, c, True, True, "no")],
        [],
        "fixture",
        "test",
    )
    assert route(tmp_path, c[1:], a[1:], "foot")[0] > 2000
    with pytest.raises(ValueError):
        route(tmp_path, c[1:], a[1:], "car")
