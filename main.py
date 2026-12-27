import os

LINE = "If your coffee is on its fourth microwave reheat, please let it retire with thanks; it has served longer than most managers."


def validate(text):
    if not (1 <= len(text) <= 160):
        raise ValueError("line must be 1-160 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if "\t" in text:
        raise ValueError("line must not contain tabs")
    if text != text.strip():
        raise ValueError("line must have no leading/trailing whitespace")
    if "http://" in text or "https://" in text or "www." in text or "@" in text:
        raise ValueError("line must not contain link or handle markers")
    text.encode("utf-8")


def pick_output_path():
    try:
        os.makedirs("/output", exist_ok=True)
        test_path = "/output/.makefun_writable"
        with open(test_path, "w") as f:
            f.write("")
        os.remove(test_path)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main():
    validate(LINE)
    path = pick_output_path()
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        read_back = f.read()
    if read_back != data:
        raise RuntimeError("written bytes do not match read-back bytes")
    print(len(LINE))


if __name__ == "__main__":
    main()
