import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = (
        r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to "
        r"(\d{1,2})(?::(\d{2}))? (AM|PM)$"
    )
    match = re.fullmatch(pattern, s.strip())
    if not match:
        raise ValueError("Invalid format")

    h1, m1, mer1, h2, m2, mer2 = match.groups()
    hour1 = int(h1)
    hour2 = int(h2)
    min1 = int(m1) if m1 is not None else 0
    min2 = int(m2) if m2 is not None else 0

    if not (1 <= hour1 <= 12 and 1 <= hour2 <= 12):
        raise ValueError("Invalid hour")
    if not (0 <= min1 <= 59 and 0 <= min2 <= 59):
        raise ValueError("Invalid minute")

    start_24 = to_24_hour(hour1, min1, mer1)
    end_24 = to_24_hour(hour2, min2, mer2)
    return f"{start_24} to {end_24}"


def to_24_hour(hour, minute, meridian):
    if meridian == "AM":
        hour = 0 if hour == 12 else hour
    else:
        hour = 12 if hour == 12 else hour + 12
    return f"{hour:02}:{minute:02}"


if __name__ == "__main__":
    main()
