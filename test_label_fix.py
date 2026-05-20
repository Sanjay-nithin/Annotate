from utils import normalize_label

def test_normalization():
    test_cases = [
        ("Turtle/tortoise", "Turtle Tortoise"),
        ("Turtle_Tortoise", "Turtle Tortoise"),
        ("turtle tortoise", "Turtle Tortoise"),
        ("Penguins", "Penguins"),
        ("Penguin", "Penguin"),
        ("Jelly Fish", "Jelly Fish"),
        ("Jelly_Fish", "Jelly Fish"),
        ("jelly-fish", "Jelly Fish"),
        ("clams", "Clams"),
        ("Corals", "Corals"),
    ]

    print(f"{'Original':<20} | {'Normalized':<20} | {'Expected':<20} | {'Status'}")
    print("-" * 75)

    passed = 0
    for original, expected in test_cases:
        normalized = normalize_label(original)
        status = "PASS" if normalized == expected else "FAIL"
        if status == "PASS":
            passed += 1
        print(f"{original:<20} | {normalized:<20} | {expected:<20} | {status}")

    print("-" * 75)
    print(f"Passed {passed}/{len(test_cases)} tests.")

    # Specific check for the mismatches identified
    turtle_slash = normalize_label("Turtle/tortoise")
    turtle_underscore = normalize_label("Turtle_Tortoise")
    print(f"\nComparing 'Turtle/tortoise' and 'Turtle_Tortoise' after normalization:")
    print(f"'{turtle_slash}' == '{turtle_underscore}' : {turtle_slash == turtle_underscore}")

    penguin_s = normalize_label("Penguins")
    penguin = normalize_label("Penguin")
    print(f"\nNote: 'Penguins' and 'Penguin' are still different:")
    print(f"'{penguin_s}' == '{penguin}' : {penguin_s == penguin}")

if __name__ == "__main__":
    test_normalization()
