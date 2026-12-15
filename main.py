"""The 5 A.M. Alarm Clock Text-Off -- one-line entry builder.

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. The judge brief asks for one
short line an alarm clock would text its owner at 5 A.M., ending with a
period, in the voice of a cheerful, faintly smug appliance; fresh and
surprising beats familiar snooze-button material, tired complaints,
lines that explain their own joke, and anything off subject. It must
land on the first read for a half-asleep person.

Candidates drafted and scored (freshness / smug-appliance voice /
first-read punch, each out of 5; snooze material banned outright):

 1. "Good morning. I already told your coffee machine you're on your
    way, so backing out now would be awkward for everyone."
    5/5/5 -- appliances conspiring behind the owner's back is fresh,
    the social-awkwardness threat is a real text-message move, and
    "awkward for everyone" lands instantly. WINNER.
 2. "Morning. You read my 4:59, so let's not pretend this is a
    surprise." 4/5/5 -- read-receipt detail is very text-native and
    smug, but the laugh is thinner than the winner's little scene.
 3. "Morning. I brought receipts: you, last night, saying five is
    fine." 4/4/4 -- receipts slang is fun, yet it leans on the
    familiar you-set-me-yourself argument.
 4. "Good morning. The moon just texted good luck with that one and
    went home." 4/3/4 -- a second texter is a nice surprise, but the
    clock itself goes quiet in its own joke.
 5. "Morning. Your pillow says take your time, which is exactly why
    nobody trusts your pillow." 4/4/4 -- pillow as bad influence is
    fresh; the distrust punch needs half a beat to parse.
 6. "Hi. This is your 5 A.M. self's lawyer, and she says you
    promised." 4/3/3 -- clever, but lawyer framing makes a
    half-asleep reader do setup work.
 7. "Hello. I am legally a clock, emotionally a bouncer, and your
    name is not on the sleep list." 3/4/3 -- bouncer image is good,
    the three-part list reads less like one text.
 8. "Good morning. I have been awake all night rehearsing this, so
    please clap with your feet." 3/4/4 -- clap with your feet is a
    clean image; rehearsing all night is a familiar appliance bit.
 9. "Morning, champ. Your dreams just clocked out and left me in
    charge." 3/4/4 -- tidy handover joke, a touch poetic for a text.
10. "Hello. Your bed just filed a restraining order, effective
    immediately." 3/3/4 -- legal paperwork from furniture, but the
    clock is only the messenger.
11. "Rise and shine. I am the only appointment today that you cannot
    reschedule by being cute." 3/5/3 -- smug and flirty, yet
    appointment humour is well worn.
12. "Good morning. I told the shower you stood it up yesterday, so it
    is expecting an apology." 4/4/3 -- same appliance-gossip family
    as the winner, but yesterday needs explaining at 5 A.M.
13. "Morning. I kept your secret all night; now you keep your promise
    all morning." 2/3/3 -- neat symmetry, no real laugh, drifts
    toward a motivational poster.
14. "Hello, gorgeous. The floor is cold, the day is short, and I am
    not negotiating." 2/4/3 -- negotiation voice is right, the
    cold-floor list is familiar morning complaint material.
15. "Good morning. Consider this a hostage negotiation where the
    hostage is your whole day." 3/3/3 -- hostage framing is dramatic
    but abstract; nothing concrete to picture.
16. "Hi. I would let you sleep, but then who would I brag to about my
    punctuality." 3/5/3 -- properly smug, though bragging about
    punctuality is the expected appliance vanity joke.

The winner keeps the clock cheerful and faintly smug, turns getting
up into avoiding an awkward social situation with the coffee machine,
and needs no explanation. It is written exactly as scored above.
"""

import os

ENTRY = (
    "Good morning. I already told your coffee machine you're on your "
    "way, so backing out now would be awkward for everyone."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert ENTRY == ENTRY.strip(), "no leading or trailing white space"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
    print(f"{ENTRY} ({len(ENTRY)} chars) -> {out_path}")


if __name__ == "__main__":
    main()
