"""Identity of sdr on the surfaces of `view/`.

The only file a repository sets for the canon's view builder: name and
language, fallback accent color, deck source and exclusions. Style, page structure
and contracts stay the canon's (`method/view.md`).
"""

# Name of the repository in page titles and navigation.
CODE = "sdr"

# Language of the few labels the build writes by itself: "en" or "it".
LANGUAGE = "en"

# Fallback accent color, for the preview: the published view takes the one
# assigned by its publisher with --accent (method kb/group-communication.md,
# «Accent of the group»; its view form is in kb/view-publishing.md). For sdr
# that is nixos, in `accents` of o3/presentations.nix; keep this copy aligned
# with it.
ACCENT = "#a21caf"

# Descriptions of the stages on the home page, in this domain's words.
DESCRIPTIONS: dict[str, str] = {
    "i1": "News from the market and findings to look at.",
    "i2": "The market read against the records: the hardware watchlist.",
    "i3": "Open verdicts, among them the alignment with the method.",
    "o1": "Open work: the points the records leave to evaluate or measure.",
    "o2": "Detail of the open tasks that need it.",
    "o3": "What the records ask of the machines and of the desk: the sheets.",
}

# No deck yet: the README tells the story.
DECK: str | None = None
DECK_BUILDER: str | None = None
LOCAL_CSS: list[str] = []

# Everything in the registers and collections is public already on GitHub.
EXCLUDED: list[str] = []
