def secure_archive(
    name: str, mode: str = "r", content: str = ""
) -> tuple[bool, str]:
    try:
        if mode == "r":
            with open(name, "r") as file:
                return True, file.read()
        if mode == "w":
            with open(name, "w") as file:
                file.write(content)
            return True, "Content successfully written to file"
        return False, f"Unknown mode: '{mode}'"
    except OSError as e:
        return False, str(e)


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    success, result = secure_archive("ancient_fragment.txt", "w", "pipi")
    print(f"Success: {success}")
    print(f"Content: \n{result}")


if __name__ == "__main__":
    main()
