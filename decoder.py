from pathlib import Path

CODES = {"A": "30", "D": "3220", "s": "3222", "Z": "320", "x": "1", "y": "0"}
ARITY = {"A": 2, "D": 2, "s": 1, "Z": 0, "x": 0, "y": 0}

def decode(word):
    def parse(i):
        for name, code in CODES.items():
            if word.startswith(code + "31", i):
                j = i + len(code)
                size = 0
                while word.startswith("31", j):
                    size += 1
                    j += 2
                children = []
                actual = 1
                for _ in range(ARITY[name]):
                    child, j, n = parse(j)
                    children.append(child)
                    actual += n
                if actual != size:
                    raise ValueError("Invalid subtree size")
                return (name, children), j, actual
        raise ValueError("Unknown symbol")
    tree, end, _ = parse(0)
    if end != len(word):
        raise ValueError("Trailing input")
    return tree

def encode(tree):
    name, children = tree
    parts = [encode(child) for child in children]
    size = 1 + sum(n for _, n in parts)
    return CODES[name] + "31" * size + "".join(w for w, _ in parts), size

def show(tree):
    name, children = tree
    return name + "(" + ", ".join(map(show, children)) + ")" if children else name

if __name__ == "__main__":
    for line in Path(__file__).with_name("input.txt").read_text().splitlines():
        left, right = line.split("=")
        a, b = decode(left), decode(right)
        assert encode(a)[0] == left and encode(b)[0] == right
        print(show(a), "->", show(b))
    print("All rules verified.")
