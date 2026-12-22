"""Moroccan income tax (IR): compare the 2026 and 2027 annual scales."""

# (upper limit in MAD, rate)
SCALES = {
    2026: [(40_000, 0), (60_000, 10), (80_000, 20), (100_000, 30),
           (180_000, 34), (float("inf"), 37)],
    2027: [(60_000, 0), (80_000, 10), (100_000, 20),
           (180_000, 34), (float("inf"), 37)],
}


def income_tax(taxable_income, year):
    """Gross annual IR on net taxable income, before any tax reductions."""
    if taxable_income < 0:
        raise ValueError("Income cannot be negative.")
    tax, lower = 0.0, 0
    for upper, rate in SCALES[year]:
        if taxable_income > lower:
            tax += (min(taxable_income, upper) - lower) * rate / 100
        lower = upper
    return tax


def main():
    try:
        income = float(input("Annual net taxable income (MAD): ").replace(" ", ""))
        old, new = income_tax(income, 2026), income_tax(income, 2027)
    except ValueError:
        print("Please enter a positive number, for example 120000.")
        return
    print(f"IR 2026: {old:,.2f} MAD")
    print(f"IR 2027: {new:,.2f} MAD")
    print(f"Annual saving: {old - new:,.2f} MAD")


if __name__ == "__main__":
    main()
