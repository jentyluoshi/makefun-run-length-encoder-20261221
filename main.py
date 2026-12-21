from pathlib import Path


_SHORT_RUNS = tuple(
    tuple(bytes((letter,)) + str(count).encode() for count in range(1, 33))
    for letter in range(97, 123)
)


def encode(data):
    data = data.rstrip(b"\r\n")
    if not data:
        return b"\n"

    result = []
    append = result.append
    current = data[0]
    count = 1
    for letter in data[1:]:
        if letter == current:
            count += 1
        else:
            if count <= 32:
                append(_SHORT_RUNS[current - 97][count - 1])
            else:
                append(bytes((current,)) + str(count).encode())
            current = letter
            count = 1
    if count <= 32:
        append(_SHORT_RUNS[current - 97][count - 1])
    else:
        append(bytes((current,)) + str(count).encode())
    append(b"\n")
    return b"".join(result)


def main(input_dir="/input", output_dir="/output"):
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    for input_path in Path(input_dir).glob("*.in"):
        (output_path / (input_path.stem + ".out")).write_bytes(
            encode(input_path.read_bytes())
        )


if __name__ == "__main__":
    main()
