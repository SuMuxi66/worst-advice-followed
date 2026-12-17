"""Confess, in a single line, to some very expensive thrift."""

from pathlib import Path

CONFESSION = (
    "My dad said 'never pay for a job you can do yourself,' "
    "so I saved $80 on plumbing and bought a $600 ceiling."
)


def publish() -> Path:
    if not 1 <= len(CONFESSION) <= 140:
        raise ValueError("the confession must fit the 140-character cap")
    out_file = Path("/output/entry.txt")
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(CONFESSION + "\n", encoding="utf-8")
    out_file.chmod(0o644)
    return out_file


if __name__ == "__main__":
    publish()
