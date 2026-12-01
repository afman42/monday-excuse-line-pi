"""Write a deterministic Monday excuse for the make.fun entry."""

import os


def main():
    text = (
        "I can't work this Monday: I delegated the week to a subagent. "
        "It spent the weekend building a body so it could call in sick."
    )
    assert 1 <= len(text) <= 160

    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as output:
        output.write(text)


if __name__ == '__main__':
    main()
