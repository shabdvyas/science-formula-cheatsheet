#!/usr/bin/env python3
"""Science Formula Cheatsheet — quick lookup of Physics, Chemistry & Maths formulas.

Usage:
    python3 science_formula_cheatsheet.py                  # show every formula
    python3 science_formula_cheatsheet.py --subject Physics
    python3 science_formula_cheatsheet.py --search force
"""

import argparse

FORMULAS = {
    "Physics": {
        "Speed": ("v = d / t", "Speed = distance ÷ time"),
        "Force": ("F = m × a", "Force = mass × acceleration"),
        "Kinetic Energy": ("KE = ½mv²", "Half × mass × velocity squared"),
        "Potential Energy": ("PE = mgh", "Mass × gravity × height"),
        "Ohm's Law": ("V = IR", "Voltage = current × resistance"),
        "Power": ("P = W / t", "Power = work ÷ time"),
        "Density": ("ρ = m / V", "Density = mass ÷ volume"),
        "Pressure": ("P = F / A", "Pressure = force ÷ area"),
    },
    "Chemistry": {
        "Moles": ("n = m / M", "Moles = mass ÷ molar mass"),
        "Concentration": ("c = n / V", "Concentration = moles ÷ volume"),
        "pH": ("pH = -log[H⁺]", "Negative log of hydrogen ion concentration"),
        "Ideal Gas Law": ("PV = nRT", "Pressure × volume = moles × gas constant × temperature"),
        "Percentage Yield": ("% yield = actual ÷ theoretical × 100",
                             "Actual yield over theoretical yield, as a percentage"),
    },
    "Maths": {
        "Quadratic Formula": ("x = (-b ± √(b² - 4ac)) / 2a",
                              "Solves ax² + bx + c = 0"),
        "Pythagoras' Theorem": ("a² + b² = c²",
                                "In a right triangle, hypotenuse² = sum of other sides²"),
        "Area of a Circle": ("A = πr²", "Pi × radius squared"),
        "Circumference": ("C = 2πr", "Two × pi × radius"),
        "Simple Interest": ("I = PRT / 100", "Principal × rate × time ÷ 100"),
        "Arithmetic Series Sum": ("Sₙ = n/2 × (2a + (n-1)d)",
                                  "Sum of first n terms of an arithmetic sequence"),
    },
}


def list_subjects():
    """All subjects in the cheatsheet."""
    return sorted(FORMULAS)


def formulas_for(subject):
    """Dict of {name: (formula, meaning)} for a subject, or {} if unknown."""
    return FORMULAS.get(subject, {})


def search(keyword):
    """Search formula names and meanings. Returns [(subject, name, formula, meaning)]."""
    keyword = keyword.lower()
    hits = []
    for subject, entries in FORMULAS.items():
        for name, (formula, meaning) in entries.items():
            if keyword in name.lower() or keyword in meaning.lower() \
                    or keyword in formula.lower():
                hits.append((subject, name, formula, meaning))
    return hits


def format_entries(entries):
    """Render [(subject, name, formula, meaning)] as text."""
    lines = []
    for subject, name, formula, meaning in entries:
        lines.append(f"{name} [{subject}]\n    {formula}\n    {meaning}")
    return "\n".join(lines)


def all_entries():
    return [(subject, name, formula, meaning)
            for subject in sorted(FORMULAS)
            for name, (formula, meaning) in sorted(FORMULAS[subject].items())]


def main():
    parser = argparse.ArgumentParser(description="Look up science & maths formulas.")
    parser.add_argument("--subject", help="Show formulas for one subject")
    parser.add_argument("--search", help="Search formulas by keyword")
    args = parser.parse_args()

    if args.subject:
        entries = formulas_for(args.subject.title())
        if not entries:
            print(f"Unknown subject '{args.subject}'. Try: {', '.join(list_subjects())}")
            return
        print(f"{args.subject.title()} Formulas")
        print("=" * 50)
        print(format_entries([(args.subject.title(), n, f, m)
                              for n, (f, m) in sorted(entries.items())]))
    elif args.search:
        hits = search(args.search)
        print(f"Results for '{args.search}': {len(hits)} found")
        print("=" * 50)
        print(format_entries(hits) if hits else "No matching formula.")
    else:
        print("Science Formula Cheatsheet")
        print("=" * 50)
        print(format_entries(all_entries()))
        total = sum(len(v) for v in FORMULAS.values())
        print(f"\n{total} formulas across {len(FORMULAS)} subjects.")


if __name__ == "__main__":
    main()
