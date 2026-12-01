# strike-slip-gps-inversion

![Best-fitting interseismic velocity profile](ajuste.png)

Least-squares inversion of GPS velocities across a locked strike-slip fault, written in Python during the MSc in Geophysics and Meteorology (University of Granada).

## Problem

GPS stations on both sides of an infinitely long strike-slip fault record fault-parallel velocities. During the interseismic period the fault is locked down to a depth *D*, so surface velocities follow the screw-dislocation model of Chinnery (1961), used by Savage & Burford (1973) for the San Andreas Fault:

U<sub>y</sub>(x) = (V<sub>0</sub> / π) · arctan((x − x<sub>f</sub>) / D)

where V<sub>0</sub> is the far-field velocity, x<sub>f</sub> the fault position and D the locking depth.

## Method

1. Velocities are referenced to the station closest to the fault.
2. A grid search explores V<sub>0</sub> (18–50 mm/yr), x<sub>f</sub> (−10 to 10 km) and D (5–20 km).
3. The best model minimises the root-mean-square misfit between observed and predicted velocities.
4. The sensitivity of the fit to the locking depth is checked by comparing models with D = 5, 10 and 25 km.

## Result

| Parameter | Best fit |
|---|---|
| Far-field velocity V<sub>0</sub> | 24 mm/yr |
| Fault position x<sub>f</sub> | 2 km |
| Locking depth D | 19 km |

## Run it

```bash
pip install -r requirements.txt
python inversion_falla.py
```

`datos.txt` holds the observations: distance to the fault (km) and velocity (mm/yr). Comments in the code are in Spanish.

## References

- Chinnery, M. A. (1961). The deformation of the ground around surface faults. *Bulletin of the Seismological Society of America*, 51(3), 355–372.
- Savage, J. C., & Burford, R. O. (1973). Geodetic determination of relative plate motion in central California. *Journal of Geophysical Research*, 78(5), 832–845.

## Author

Ángel Salazar Herrero
