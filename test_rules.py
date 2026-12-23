from rules import can_create, order_status

LIMIT_CASES = [
    ((2, 100), True),   # TC1: minimum valid people (2) and minimum total (100)
    ((1, 100), False),  # TC2: just below people limit (1)
]

SPECIAL_CASES = [
    ((99,), "on_hold"),  # TC3: just below 100 SAR
    ((100,), "ready"),   # TC4: exactly at 100 SAR
]

if __name__ == "__main__":
    for (people, total_sar), expected in LIMIT_CASES:
        actual = can_create(people, total_sar)
        assert actual == expected, f"LIMIT_CASES {(people, total_sar)}: got {actual}, expected {expected}"

    for (total_sar,), expected in SPECIAL_CASES:
        actual = order_status(total_sar)
        assert actual == expected, f"SPECIAL_CASES {total_sar}: got {actual}, expected {expected}"

    print("All tests passed.")
