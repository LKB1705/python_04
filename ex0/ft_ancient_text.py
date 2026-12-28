import sys
import typing


def afficher(fichier: typing.IO[str]) -> None:
    print(fichier.read(), end="")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage : python3 ft_ancien_text.py <fichier>")
    else:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        try:
            f = open(sys.argv[1])
            print("---\n")
            afficher(f)
            print("\n---\n")
            f.close()
            print(f"File '{sys.argv[1]}' closed.")
        except OSError as e:
            print(f"Error opening file '{sys.argv[1]}': {e}")


if __name__ == "__main__":
    main()
