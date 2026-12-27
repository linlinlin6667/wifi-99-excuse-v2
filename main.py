#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

A deterministic comedy tournament over 33 hand-written candidate excuses,
covering reversal, personification, burnout, tsundere, dark humor, puns,
minimalism and epic bathos. Each line is rubric-scored by a human editor on
topic fit, punchline strength and memorability (0-10 each); the program
combines the rubric with brevity and setup->payoff structure, and writes
the champion to /output/entry.txt (./entry.txt on local runs).
No dependencies, no network, same output every run.
The champion is the reversal entry: a personified final percent with
standards, judging the reader's search history.
"""
import os

# (mechanism, line, topic_fit, punchline, memorability)
CANDIDATES = [
    ('reversal', '99% downloaded. The final percent saw your search history and respectfully declined.', 10, 10, 10),
    ('burnout', "I gave you 99%. The last 1% is my severance package — I've blinked in this corner for six years and nobody's said thank you.", 9, 9, 9),
    ('minimalist', "That last percent? It's the tip. You never tip.", 8, 9, 9),
    ('tsundere', 'I carried 99% of your download through walls, weather and your microwave — the last 1% is where I keep my self-respect.', 9, 8, 8),
    ('specific', "Your download is at 99% because I round down for people who named me 'WiFi-2.4GHz_PleaseWork'.", 9, 8, 8),
    ('paywall', '99% was the free trial. The remaining percent is a premium feature, and I am the entire paywall.', 8, 8, 7),
    ('union', 'I carried 99% through two walls and a microwave. The last percent is union-mandated rest.', 9, 8, 7),
    ('couples-therapy', "99% is where I remember you only restart me when you're angry. This is couples therapy now.", 8, 8, 8),
    ('household', "The last 1% is behind the couch with the remote, the batteries, and every charger you've ever owned.", 8, 7, 8),
    ('wellness', "I stopped at 99% so you'd finally look up, blink, and hydrate. You're welcome.", 8, 7, 7),
    ('eye-contact', 'The final 1% requires eye contact. Come unplug me like you mean it.', 8, 8, 7),
    ('motivation', '99% delivered; the rest is buffering in the same place your motivation went in March.', 8, 7, 7),
    ('wildlife', "I don't drop downloads. I release them back into the wild at 99%, where they belong.", 8, 7, 7),
    ('resolutions', "I got you to 99% on a signal weaker than your New Year's resolutions. The rest is on you.", 8, 7, 7),
    ('apology', '99% done. The remaining 1% is loading the apology you owe me for kicking my power cord.', 9, 7, 7),
    ('hope', 'I paused at 99% to savor the only moment you ever look at me with hope.', 8, 7, 8),
    ('castle', 'The last 1% is in another castle. I am also in another castle. Please stop shaking me.', 7, 7, 7),
    ('better-home', 'Your file is 99% here and 1% in a better home, where the router gets dusted.', 8, 7, 7),
    ('feedback', "I work 24/7, no weekends, and my only feedback is you yelling 'the Wi-Fi's down.' 99% is generous.", 8, 7, 6),
    ('password', "At 99% I remembered: you still haven't changed my password from 'password123.' We need to talk.", 8, 7, 7),
    ('retirement', "The download didn't fail. It achieved 99% and retired early, like we all dream of.", 8, 7, 7),
    ('loop', "99%: because finishing would mean you'd immediately start another download and we'd do this forever.", 8, 6, 6),
    ('blame', "I stopped at 99% — the exact percentage of this household's problems I get blamed for.", 9, 7, 7),
    ('neighbor', "The last percent is stuck behind your neighbor's baby monitor and his 47 smart bulbs. Take it up with Greg.", 8, 7, 7),
    ('dialup', 'I delivered 99% at full speed. The final percent is traveling by dial-up for dramatic effect.', 8, 6, 6),
    ('notice', "Consider 99% my two weeks' notice.", 7, 8, 8),
    ('blink', "I blinked. Literally. My one job is blinking, and somehow that's still your fault at 99%.", 8, 6, 6),
    ('desktop', 'The file reached 99%, looked at your desktop, and chose death.', 8, 8, 7),
    ('subscription', '99% complete. The last 1% is a subscription you forgot to cancel, like everything else.', 8, 6, 6),
    ('snacks', "I didn't lose the last percent. I hid it where you hide the good snacks.", 8, 7, 7),
    ('limit', 'Your download hit 99% and I hit my limit. We both need a restart and a snack.', 8, 6, 6),
    ('guest-towels', 'The remaining 1% is reserved for guests, like the good towels.', 7, 7, 7),
    ('compliment', "99% was free. The last percent costs one (1) compliment. I accept 'good router.'", 8, 8, 8),
]


def score(entry) -> float:
    mechanism, line, topic, punch, memory = entry
    if not (1 <= len(line) <= 180):
        return -1.0
    rubric = topic * 0.35 + punch * 0.40 + memory * 0.25
    brevity = 1.0 - len(line) / 360.0          # shorter lands faster
    twist = 0.3 if ". " in line or " — " in line or ": " in line else 0.0
    return rubric + brevity + twist


def ranked():
    return sorted(CANDIDATES, key=score, reverse=True)


def main() -> None:
    winner = ranked()[0][1]
    assert 1 <= len(winner) <= 180
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(winner)


if __name__ == "__main__":
    main()
