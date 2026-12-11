"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'House Notes': 'Arizona RP entry called House Notes.',
    'Job Menu': 'Job Menu for Arizona RP.',
    'Family Checklist jmy': 'Preset Family Checklist jmy on the Arizona RP page.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# b3um-78ba
