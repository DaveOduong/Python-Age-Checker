def check_age(age: int) -> str:
    if age < 0:
        return "Invalid age: age cannot be negative."
    elif age < 13:
        return "Child (under 13)"
    elif age < 18:
        return "Minor / Teenager (13–17)"
    elif age < 65:
        return "Adult (18–64)"
    else:
        return "Senior (65+)"


def main() -> None:
    raw_input = input("Enter your age: ").strip()
    try:
        age = int(raw_input)
    except ValueError:
        print("Please enter a valid whole number.")
        return

    print(check_age(age))


if __name__ == "__main__":
    main()
