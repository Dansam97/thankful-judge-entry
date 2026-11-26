import os

ENTRY = """Between one entry and the next there is a breath. You take it, every time, without thinking about it — the small pause where the last voice fades and the next one hasn't started. I wrote this for that pause. Not to win it, only to fill it with something kind. Thank you for all the pauses you have given us: the ones where you stopped, reread a line, and let it change your mind a little. That is the whole job, and you do it gently. Rest a moment in this one. It asks nothing of you except to be read."""

def main():
    # Fail loudly instead of writing an entry the gate would reject.
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
