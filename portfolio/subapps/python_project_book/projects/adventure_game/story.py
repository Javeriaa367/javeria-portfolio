"""
The adventure's story tree, factored out of adventure.py so the
Flask web version can walk it one click at a time while staying
in perfect sync with the original branches (left/right, then
swim/walk or fight/run).

Each node has:
- "text": the narration shown at that point
- "choices": {choice_label: next_node_key} (omitted for endings)
- "ending": True if this node has no further choices
"""

STORY = {
    "start": {
        "text": "You are in a dark forest. Do you want to go left or right?",
        "choices": {"left": "river", "right": "bear"},
    },
    "river": {
        "text": "You see a river. Do you want to swim across or walk along the bank?",
        "choices": {"swim": "river_swim", "walk": "river_walk"},
    },
    "bear": {
        "text": "You encounter a bear! Do you want to fight or run?",
        "choices": {"fight": "bear_fight", "run": "bear_run"},
    },
    "river_swim": {
        "text": "You swim across the river and find an alligator!",
        "ending": True,
    },
    "river_walk": {
        "text": "You walk along the bank and find a treasure chest!",
        "ending": True,
    },
    "bear_fight": {
        "text": "You fight the bear and win! You find a hidden cave with treasure!",
        "ending": True,
    },
    "bear_run": {
        "text": "You run away from the bear and find a safe path out of the forest!",
        "ending": True,
    },
}
