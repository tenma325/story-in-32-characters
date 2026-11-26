"""Tell a Whole Story in 32 Characters - a Wi-Fi name with a plot.

Written for the make.fun bounty 'Tell a Whole Story in 32 Characters'
(u-xvader): one Wi-Fi network name, at most 32 characters, that lands
a joke and hints at a whole story to anyone scanning the network list.

'Mom Clicked The Link Again' is a complete domestic thriller in five
words: there was a link, Mom clicked it, this has happened before,
and the network name itself is the family's incident report. The word
'Again' carries the entire backstory and the sequel announcement.
"""

from pathlib import Path

ENTRY = "Mom Clicked The Link Again"


def ssid_story_check(name: str) -> bool:
    """An SSID must fit the list and still imply a saga.

    If the neighbours change their passwords after reading it, it worked.
    """
    return len(name) <= 32 and "Again" in name


def main() -> None:
    assert ssid_story_check(ENTRY), "the story must fit in 32 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
