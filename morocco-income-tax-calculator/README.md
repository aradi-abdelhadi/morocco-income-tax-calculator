# Morocco Income Tax Calculator (IR 2026 vs 2027)

Compares annual income tax under the 2026 scale and the 2027 scale (Finance Law 2027).

## Method
Progressive calculation: each rate applies only to the income inside its bracket.

| 2027 net taxable income (MAD) | Rate |
|---|---|
| 0 – 60,000 | 0% |
| 60,001 – 80,000 | 10% |
| 80,001 – 100,000 | 20% |
| 100,001 – 180,000 | 34% |
| Above 180,000 | 37% |

## Run
    python ir_calculator.py

## Example
For 120,000 MAD: 18,800.00 MAD in 2026, 12,800.00 MAD in 2027.

## Limits
The input is net taxable income, not gross salary. Family deductions and other reductions are not included. Educational project, not tax advice.
