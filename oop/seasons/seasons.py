from datetime import date
import sys
import inflect


def main():
    birth_str = input("Date of Birth: ")
    birth_date = parse_date(birth_str)
    minutes = minutes_lived(birth_date, date.today())
    print(format_minutes(minutes))


def parse_date(s):
    try:
        return date.fromisoformat(s.strip())
    except ValueError:
        sys.exit("Invalid date")


def minutes_lived(birth_date, today):
    delta = today - birth_date
    return delta.days * 24 * 60


def format_minutes(minutes):
    p = inflect.engine()
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
