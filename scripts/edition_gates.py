"""Private child exit protocol. Never parse output containing untrusted source text."""
from enum import IntEnum
import os


# Existing CLI contracts. The same number can mean different things per command.
class Curate(IntEnum):
    INPUT = 2
    REJECTED = 3


class Writer(IntEnum):
    CURATION = 3
    MARKDOWN = 4


class Build(IntEnum):
    # Deterministic priority for simultaneous issues, independent of network order.
    URL_STRUCTURE = 30
    URL_BLUESKY = 31
    URL_DEAD = 32
    URL_ACCESS = 33
    URL_LIVE = 34
    ENCODING = 35
    IO = 36
    DEPENDENCY = 37
    DIGESTS = 58
    SITE = 59
    FEEDS = 60
    WEEKLY = 61
    METADATA = 62


class Digest(IntEnum):
    INPUT = 40
    PROVENANCE = 41
    MARKDOWN = 42
    LINEAGE = 43
    SURFACES = 44


class SEO(IntEnum):
    EMPTY = 50
    PAGES = 51
    SITEMAP = 52


def rejection(reason, default=1):
    """Standalone tools retain their normal failure codes and messages."""
    return int(reason) if os.environ.get('AIGREGATOR_GATE_CODES') == '1' else default
