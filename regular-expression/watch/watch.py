import re


def main():
    print(parse(input("HTML: ")))


def parse(s):
    match = re.search(
        r'<iframe[^>]*\bsrc="https?://(?:www\.)?youtube\.com/embed/([A-Za-z0-9_-]+)"[^>]*></iframe>',
        s,
    )
    if not match:
        return None
    return f"https://youtu.be/{match.group(1)}"


if __name__ == "__main__":
    main()
