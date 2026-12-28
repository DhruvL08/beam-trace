# beam-trace

Calculate deflection along a cantilever under multiple point loads.

Use metres, newtons and flexural rigidity EI in N m². Loads are [distance from clamp, signed force]. Linear Euler–Bernoulli superposition assumes a slender prismatic beam and small displacements.

## Try the example

Run with Python 3.10+ from this directory. Only the standard library is required.

```sh
python main.py
python test.py
```

Copy [example.json](example.json) to `input.json`, edit the values and run `python main.py input.json`. The command prints JSON to standard output. To use it in another script, import `run` from `main` and pass the input fields as keyword arguments.

## Example output

```json
{
  "clamp_moment_Nm": 1.95,
  "profile": [
    {
      "x_m": 0,
      "deflection_mm": 0
    },
    {
      "x_m": 0.03,
      "deflection_mm": 0.020035714285714278
    },
    {
      "x_m": 0.06,
      "deflection_mm": 0.0767142857142857
    },
    {
      "x_m": 0.09,
      "deflection_mm": 0.1648928571428571
    },
    {
      "x_m": 0.12,
      "deflection_mm": 0.27942857142857136
    },
    {
      "x_m": 0.15,
      "deflection_mm": 0.4151785714285713
    },
    {
      "x_m": 0.18,
      "deflection_mm": 0.5673214285714285
    },
    {
      "x_m": 0.21000000000000002,
      "deflection_mm": 0.7323214285714287
    },
    {
      "x_m": 0.24,
      "deflection_mm": 0.9069642857142856
    },
    {
      "x_m": 0.26999999999999996,
      "deflection_mm": 1.088035714285714
    },
    {
      "x_m": 0.3,
      "deflection_mm": 1.2723214285714282
    }
  ]
}
```
