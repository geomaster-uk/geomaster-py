from math import isclose
from geomaster import minimum_curvature

def test_vertical():
    r = minimum_curvature([0, 100, 200], [0, 0, 0], [0, 0, 0])
    assert r["tvd"] == [0, 100, 200] and r["north"] == [0, 0, 0]

def test_straight_inclined():
    r = minimum_curvature([0, 100], [30, 30], [90, 90])
    assert isclose(r["tvd"][1], 100 * 0.8660254, rel_tol=1e-6)
    assert isclose(r["east"][1], 50, rel_tol=1e-6) and abs(r["north"][1]) < 1e-9

def test_quarter_circle():
    # 0 to 90 deg build over an arc of radius R: TVD = R, horizontal = R
    R = 1000.0
    L = 3.141592653589793 / 2 * R
    r = minimum_curvature([0, L], [0, 90], [0, 0])
    assert isclose(r["tvd"][1], R, rel_tol=1e-9) and isclose(r["north"][1], R, rel_tol=1e-9)
