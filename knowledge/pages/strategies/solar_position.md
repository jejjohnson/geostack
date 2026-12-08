# solar_position

Taught in: geospatial (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `transformation`.
Rung: algorithm.
Layer: general.

The Sun's zenith and azimuth angles at a place and an instant.

## What the name hides

That local solar time is not clock time: it differs by the longitude within the time zone and by the equation of time, up to sixteen minutes.
Near the horizon, refraction lifts the Sun by half a degree, and whether that is included is a setting.

## In maths

```text
cos θ_s = sin φ sin δ + cos φ cos δ cos h, with δ the Sun's declination and h its hour angle
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `lonlat` | ({element}, coord) | `degree` |
| input | `time` | ({element}) | `s` |
| output | `zenith` | ({element}) | `degree` |
| output | `azimuth` | ({element}) | `degree` |

## What it can answer

| Answer | Criterion | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sun_angles` | none |

## Costs

| Axis | Declared | Basis |
| --- | --- | --- |
| time | `200*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Other notations

```tex
['\\cos \\theta_s = \\sin \\varphi \\sin \\delta + \\cos \\varphi \\cos \\delta \\cos h']
```

```numpy
cos_zenith = np.sin(lat) * np.sin(declination) + np.cos(lat) * np.cos(declination) * np.cos(hour_angle)
```
