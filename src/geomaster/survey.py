"""Directional survey calculations."""

from math import acos, cos, radians, sin, tan
from typing import Dict, List, Sequence


def minimum_curvature(
    md: Sequence[float],
    inc: Sequence[float],
    azi: Sequence[float],
    tvd0: float = 0.0,
    north0: float = 0.0,
    east0: float = 0.0,
    dls_course: float = 30.0,
) -> Dict[str, List[float]]:
    """Compute well positions from a survey with the minimum curvature method.

    Args:
        md: measured depths, increasing.
        inc: inclinations in degrees.
        azi: azimuths in degrees.
        tvd0, north0, east0: position of the first station.
        dls_course: course length for dogleg severity (30 for deg/30 m, 100 for deg/100 ft).

    Returns:
        A dict with lists "md", "tvd", "north", "east" and "dls" (one value per station,
        same depth unit as md).
    """
    n = len(md)
    if not (len(inc) == len(azi) == n):
        raise ValueError("md, inc and azi must have the same length")
    if n == 0:
        return {"md": [], "tvd": [], "north": [], "east": [], "dls": []}

    tvd, north, east, dls = [tvd0], [north0], [east0], [0.0]
    for k in range(1, n):
        d_md = md[k] - md[k - 1]
        if d_md < 0:
            raise ValueError("md must be increasing")
        i1, i2 = radians(inc[k - 1]), radians(inc[k])
        a1, a2 = radians(azi[k - 1]), radians(azi[k])

        c = cos(i2 - i1) - sin(i1) * sin(i2) * (1.0 - cos(a2 - a1))
        beta = acos(max(-1.0, min(1.0, c)))
        rf = 1.0 if beta < 1e-9 else 2.0 / beta * tan(beta / 2.0)
        half = d_md / 2.0 * rf

        north.append(north[-1] + half * (sin(i1) * cos(a1) + sin(i2) * cos(a2)))
        east.append(east[-1] + half * (sin(i1) * sin(a1) + sin(i2) * sin(a2)))
        tvd.append(tvd[-1] + half * (cos(i1) + cos(i2)))
        dls.append(0.0 if d_md == 0 else beta * 180.0 / 3.141592653589793 * dls_course / d_md)

    return {"md": list(md), "tvd": tvd, "north": north, "east": east, "dls": dls}
