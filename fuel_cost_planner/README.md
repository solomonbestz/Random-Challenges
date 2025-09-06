# FuelCalc — Trip Fuel & Cost CLI (Python)

A tiny command-line tool that computes **total litres** and **total cost** for a trip (or repeated trips).

## Features
- Flags-based interface (`--distance-km`, `--efficiency-km-per-litre`, `--price-per-litre`, `--rounds`)
- Input validation with clear error messages
- Human output **or** `--json` machine-readable output
- Proper non-zero exit codes on invalid input

## Usage

```bash
python main.py --distance-km <km> \
  --efficiency-km-per-litre <km_per_litre> \
  --price-per-litre <currency_per_litre> \
  [--rounds <int>] [--json]
Arguments
--distance-km (float, required): Trip distance in kilometres.

--efficiency-km-per-litre (float, required): Vehicle efficiency in km per litre.

--price-per-litre (float, required): Fuel price per litre.

--rounds (int, default 1): Number of identical trips.

--json (flag): Output results as JSON instead of text.
```

Examples
Text output

```bash
python main.py --distance-km 250 --efficiency-km-per-litre 12.5 --price-per-litre 950
# -> 
# Total litres: 20.00
# Total cost: 19000.00
```

JSON output

```bash
python main.py --distance-km 120 --efficiency-km-per-litre 10 --price-per-litre 850 --rounds 2 --json
# -> {"total_litres": 24.0, "total_cost": 20400.0}
```

Error handling & exit codes
Missing required args:

prints: Missing required inputs: --distance-km, --efficiency-km-per-litre, --price-per-litre

exits 2

Invalid domain (≤ 0):

prints: Invalid input: all numeric values must be > 0 (including --rounds)

exits 2