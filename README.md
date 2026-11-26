# geomaster

Python tools for geosteering and well data, from the team behind [GeoMaster](https://geomaster.uk), the geosteering software.

GeoMaster® is registered in the United Kingdom (UK00004424070).

This is an early release. It currently contains directional survey calculations. Reading and writing LAS files and more well data formats are planned.

## Install

```bash
pip install geomaster
```

## Calculate TVD from a directional survey (minimum curvature)

```python
from geomaster import minimum_curvature

result = minimum_curvature(
    md=[0, 500, 1000, 1500],
    inc=[0, 10, 30, 60],
    azi=[0, 45, 45, 50],
)

print(result["tvd"])    # true vertical depth at each station
print(result["north"])  # northing offset
print(result["east"])   # easting offset
print(result["dls"])    # dogleg severity, deg/30 by default (use dls_course=100 for deg/100 ft)
```

No dependencies, pure Python 3.9+.

## Work on the well in GeoMaster

To correlate logs, geosteer a horizontal well and share interpretations with your team, use [GeoMaster](https://geomaster.uk).

## License

MIT
