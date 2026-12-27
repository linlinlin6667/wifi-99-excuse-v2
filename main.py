#!/usr/bin/env python3
"""The router at 99 percent, given one line to explain itself.

Second draft, rebuilt as a small judging machine: every candidate is
tagged with the comic mechanism it uses, scored on three editor marks,
then nudged by two mechanical bonuses. The winner is written out as a
single line of at most 180 characters, exactly as the brief demands.
"""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Excuse:
    mechanism: str
    text: str
    topic: int
    punch: int
    memory: int


FIELD = [
    Excuse("reversal", "99% downloaded. The final percent saw your search history and respectfully declined.", 10, 10, 10),
    Excuse("deadpan", "Download paused at 99%. The router has reviewed your choices and needs a minute.", 9, 8, 8),
    Excuse("bureaucrat", "Your last percent is pending approval. Form 99-B was filed in triplicate.", 8, 8, 7),
    Excuse("romance", "I carried your file 99% of the way. The rest is where I play hard to get.", 8, 7, 7),
    Excuse("hostage", "Nice download. Shame if the final percent stayed behind the microwave forever.", 8, 8, 6),
    Excuse("therapy", "At 99% I realised we only talk when something breaks. I need boundaries.", 8, 7, 8),
    Excuse("gambler", "99% is where I always fold. Ask anyone at the poker table in the attic.", 7, 7, 6),
    Excuse("chef", "The download is 99% done and resting. Great chefs never rush the final percent.", 8, 7, 6),
    Excuse("librarian", "Shh. The last percent is overdue and hiding between the encyclopedias.", 7, 8, 7),
    Excuse("union", "99% delivered. The remaining percent is on a legally protected coffee break.", 9, 8, 7),
    Excuse("ghost", "The final percent saw the other devices on this network and quietly moved out.", 8, 7, 7),
    Excuse("dramatic", "Ninety-nine percent! Then, like all great tragedies, the connection chose silence.", 8, 6, 7),
    Excuse("accountant", "I balanced your download to 99%. The last percent is a rounding error with feelings.", 8, 7, 6),
    Excuse("cat", "I knocked the last percent off the table. I will not be explaining myself.", 7, 8, 8),
    Excuse("weather", "99% arrived safely. The final percent is delayed by emotional weather.", 7, 6, 6),
    Excuse("bouncer", "Your download is 99% in. The last percent is not on the list tonight.", 8, 7, 7),
    Excuse("museum", "The missing percent is now an exhibit: 'Unfinished Business, mixed media.'", 7, 7, 7),
    Excuse("dentist", "Open wide. The last percent is stuck behind a molar of pure interference.", 7, 6, 5),
    Excuse("pilot", "We are cruising at 99%. The final percent has left the aircraft for personal reasons.", 8, 7, 6),
    Excuse("gardener", "I pruned your download at 99%. It will grow back stronger, probably.", 7, 6, 6),
    Excuse("detective", "99% of the file is here. The last percent left only a blinking light and questions.", 8, 7, 7),
    Excuse("monk", "At 99%, I achieved stillness. Your download may join me in meditation.", 7, 6, 7),
    Excuse("salesman", "99% was the demo. The full download experience starts at just one restart.", 8, 7, 6),
    Excuse("grandma", "I got you to 99%, sweetie. The rest is in the good drawer, ask your grandfather.", 7, 7, 7),
    Excuse("referee", "Play stopped at 99%. The final percent was offside and everyone knows it.", 7, 7, 6),
    Excuse("pirate", "Ninety-nine percent of the treasure is aboard. The last percent walks the plank.", 7, 6, 6),
    Excuse("scientist", "Hypothesis: 99%. Experiment ongoing. The last percent refuses peer review.", 7, 7, 6),
    Excuse("landlord", "Your download pays for 99% of the bandwidth. The last percent is a shared amenity.", 8, 7, 6),
    Excuse("poet", "Ninety-nine percent of a poem, and the last line eludes us both.", 7, 6, 7),
    Excuse("mechanic", "Good news: 99% works. Bad news: the last percent is making a noise I do not like.", 8, 7, 6),
    Excuse("spy", "The final percent has gone dark. If asked, this download never reached 99%.", 8, 7, 7),
    Excuse("teacher", "99% is an A. The last percent is extra credit you did not earn.", 8, 8, 7),
    Excuse("minimal", "99%. I said what I said.", 8, 7, 8),
]

WEIGHTS = {"topic": 0.35, "punch": 0.40, "memory": 0.25}


def judge(entry: Excuse) -> float:
    """Editor marks first, then brevity and a setup-payoff bonus."""
    if not 1 <= len(entry.text) <= 180:
        return -1.0
    marks = (entry.topic * WEIGHTS["topic"]
             + entry.punch * WEIGHTS["punch"]
             + entry.memory * WEIGHTS["memory"])
    brevity = 1.0 - len(entry.text) / 360.0
    turn = 0.3 if any(mark in entry.text for mark in (". ", " — ", ": ")) else 0.0
    return marks + brevity + turn


def leaderboard():
    """Every excuse, best first; ties keep the earlier entry ahead."""
    return sorted(FIELD, key=judge, reverse=True)


def champion() -> str:
    """The single line the router finally agrees to say out loud."""
    winner = leaderboard()[0]
    assert winner.mechanism == "reversal"
    return winner.text


def main() -> None:
    line = champion()
    assert 1 <= len(line) <= 180
    folder = "/output" if os.path.isdir("/output") else "."
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
