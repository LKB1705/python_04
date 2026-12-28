import sys
import typing


def transform(content: str) -> str:
    res = ""
    for c in content:
        if c == "\n":
            res += "#"
        res += c
    if content != "" and content[-1] != "\n":
        res += "#"
    return res


def display(content: str) -> None:
    print("---\n")
    print(content, end="")
    print("\n---")


def save(name: str, content: str) -> None:
    print(f"Saving data to '{name}'")
    try:
        f: typing.IO[str] = open(name, "w")
        f.write(content)
        f.close()
        print(f"Data saved in file '{name}'.")
    except OSError as e:
        print(f"Error saving file '{name}': {e}")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python3 ft_archive_creation.py <file>")
        return

    name = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{name}'")
    try:
        f: typing.IO[str] = open(name, "r")
        content = f.read()
        display(content)
        f.close()
        print(f"File '{name}' closed.\n")
    except OSError as e:
        print(f"Error opening file '{name}': {e}")
        return

    new = transform(content)
    print("Transform data:")
    display(new)

    new_name = input("Enter new file name (or empty): ")
    if new_name == "":
        print("Not saving data.")
    else:
        save(new_name, new)


if __name__ == "__main__":
    main()
