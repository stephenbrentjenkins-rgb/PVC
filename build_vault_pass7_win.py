#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build the standalone POPEYE vs. CTHULHU Obsidian vault (Pass 7).
Standalone: not part of any GameVault / Ironthorn structure.
Source of truth: popeye_vs_cthulhu_7.fountain (Pass 7, ~94 pp).
Where beat sheet and script disagree on act breaks or scene count, the script wins.

Pass 7 changes vs Pass 6 (prologue rebuild + boots motif):
  - Prologue rewritten: Pappy no longer "jumps." The captain demonstrates how the
    Sleeper takes (boots squared at the rail, no splash); Bluto ushers; Pappy escapes
    by whaleboat. Old S02 "The Plunge" replaced by S02 "The Whaleboat".
  - New CAPTAIN (Margaret Anne) character note.
  - New scene: the warehouse of boots at the Act One out (renumbers Act One; total 80).
  - New Lore note: "How the Sleeper Takes" (the boots rule; takes the willing, never
    bodies). Boots threaded through Bluto / Roy / Pappy / Sleeper / Margaret Anne.
  - Version/page strings and act-break pages updated.

OUTPUT PATH: set the env var POPEYE_VAULT_OUT to override. Defaults to a sandbox path;
a Windows run can point it at the real vault parent. The script rmtree's
<out>/PopeyeVault and rebuilds it, then writes <out>/PopeyeVault.zip beside it.
"""
import os, shutil, zipfile

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Default: a PopeyeVault_pass7 folder beside this script. Override with POPEYE_VAULT_OUT.
OUT_ROOT = os.environ.get("POPEYE_VAULT_OUT", os.path.join(_SCRIPT_DIR, "PopeyeVault_pass7"))
VAULT = os.path.join(OUT_ROOT, "PopeyeVault")
if os.path.exists(VAULT):
    shutil.rmtree(VAULT)
os.makedirs(VAULT)

def write(relpath, content):
    for part in relpath.split("/"):
        bad = set(part) & set('<>:"\\|?*')
        assert not bad, f"Windows-illegal char(s) {bad} in filename: {part!r}"
    full = os.path.join(VAULT, relpath)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content.rstrip() + "\n")

def fm(d):
    lines = ["---"]
    for k, v in d.items():
        if isinstance(v, list):
            if not v:
                lines.append(f"{k}: []")
            else:
                lines.append(f"{k}:")
                for item in v:
                    lines.append(f'  - "{item}"')
        else:
            lines.append(f'{k}: "{v}"')
    lines.append("---")
    return "\n".join(lines) + "\n\n"

# ===========================================================================
# README
# ===========================================================================
write("README.md", """# POPEYE vs. CTHULHU — Reference Vault

A standalone Obsidian vault for the screenplay *Popeye vs. Cthulhu* (Pass 7,
~94 pages, 80 master scenes). Written by Stephen Brent Jenkins.

Cosmic horror / action-thriller. Innsbrook, Massachusetts, October 1932.

## Start here

Open the `_MOCs/` folder. Each Map of Content indexes one category:

- [[Characters MOC]]
- [[Places MOC]]
- [[Scenes MOC]]
- [[Themes MOC]]
- [[Lore MOC]]

## How to use it

1. Point Obsidian at the `PopeyeVault` folder as a vault.
2. Open a MOC and follow the links.
3. Press `Ctrl/Cmd+G` for the graph view. Popeye, Olive, Bluto, the Asylum,
   and the Church will read as the hub notes; that web is the point.

## Conventions

- YAML frontmatter on every note (`type`, `status`, `page`, links) so the
  optional **Dataview** plugin can query it.
- Page numbers reference the Pass 7 script.
- Scenes are organized by the **script's** act breaks, not the beat sheet's:
  Act One ends ~p.26, Act Two ends ~p.69, Act Three runs to ~p.94.
- POV/INSERT shots (the wardrobe, the six asylum cells, the tin) are folded
  into their parent scene as bullets rather than split into separate notes.

## Pass 7 note

The 1912 prologue was rebuilt. The Sleeper takes the *willing*, never bodies:
the taken unlace their boots, square them at the rail, and walk into the sea
without a splash. Young Pappy escapes by whaleboat, not by jumping. The boots
recur as a motif — the row on the *Margaret Anne*, the warehouse of boots in
Act One, Roy barefoot on the pier. See [[How the Sleeper Takes]] and
[[The Boots]].

## Source of truth

The screenplay is canon. If a note conflicts with the script, the script is
right — regenerate rather than editing notes in place. Known internal
inconsistencies in the script itself are logged, unresolved, in
[[Continuity & Open Questions]].
""")

# ===========================================================================
# CHARACTERS
# ===========================================================================
characters = [
    ("Popeye", {"type":"character","role":"lead","age":"46","status":"alive","first_appearance":"p.2","tags":["#character","#lead"]},
     """# Popeye

A forty-six-year-old merchant sailor. Built like he was carved from something
harder than meat, pipe clenched unlit in his teeth, one eye squinted from old
habit or old injury. Rows into [[Innsbrook]] looking for his father, [[Poppy Pappy]].

He is the cult's **primary vessel** — the man from the marked bloodline the rite
has been waiting for. [[Swee'Pea]] is only the backup. Everything that pulled
Popeye to Innsbrook over the past year was [[Bluto Brutus]] reeling him in.

Carries [[The Tin]]: a single green [[The Leaf|leaf]] that makes him briefly more
than a man when chewed. It runs out in three to five minutes and there is almost
none left by the end.

## Function

The protagonist. Refuses to run, refuses to choose between his father and the
boy, refuses to apologize twice. Beats [[Bluto Brutus]] to death with a splintered
pew and rams the [[The Hesperus|Hesperus]] into [[The Sleeper]] mid-rise.

## Defining lines

- "Found ya."
- "She ain't gotta be my friend. She's gotta be useful."
- "All right, ya got me down. Once. Won't be twice."
- "We did sorry already."

## Key scenes

- [[S03 - Popeye Rows In]]
- [[S34 - Pappy's Cell]]
- [[S44 - The Cellar Confession (II)]]
- [[S64 - Popeye and Bluto]]
- [[S76 - The Ramming]]
- [[S80 - Dawn (Swee'Pea's Eyes)]]

## Related

- [[Poppy Pappy]] · [[Olive Oyl]] · [[Swee'Pea]] · [[Grandma Popeye]] · [[Bluto Brutus]]

#character #lead #act-one #act-two #act-three
"""),
    ("Poppy Pappy", {"type":"character","role":"lead","age":"late 70s","status":"dead","first_appearance":"p.1 / p.36","tags":["#character","#lead"]},
     """# Poppy Pappy

Popeye's father. Late seventies. A sailor since 1880, a brawler since 1875. In
1912, as **Young Pappy** aboard the [[The Margaret Anne|Margaret Anne]], he felt
his own hands going to his bootlaces without his deciding — [[Bluto Brutus|Young
Bluto]] smiling, offering to help — and made the only escape left: not the sea,
which is the mouth, but a [[S02 - The Whaleboat|whaleboat]] over the side. He ran from
[[The Sleeper]] for twenty years and it kept calling. See [[How the Sleeper Takes]].

[[Bluto Brutus]] brought him back to [[Innsbrook]] and into [[Innsbrook Asylum]]
to use him as **bait** for Popeye. He is too broken to be a vessel, which is the
only thing that kept the rite off him.

A piece of [[The Leaf]] buys him three to five minutes of lucidity. He spends his
last clear window fighting three cultists in the plaza and dies holding
[[Swee'Pea]] behind his legs.

## Defining lines

- "I did not write you a letter."
- "If ya gotta choose between me and the boy, ya choose the boy."
- "Don't gotta win. Just gotta hold."
- "Tell my boy I made it three."

## The drift

When the leaf fades he loops on one phrase: *"...in the angle, son, the angle is
the door..."* — which turns out to describe [[The Fold]] literally. See
[[The Angle Is the Door]].

## Key scenes

- [[S01 - The Margaret Anne, 1912]]
- [[S02 - The Whaleboat]]
- [[S34 - Pappy's Cell]]
- [[S54 - Pappy's Fight]]
- [[S55 - Made It Three]]

## Related

- [[Popeye]] · [[Grandma Popeye]] · [[Bluto Brutus]] · [[Swee'Pea]] · [[Eugene]] · [[The Captain]]

#character #lead #act-one #act-two
"""),
    ("Olive Oyl", {"type":"character","role":"lead","age":"late 30s","status":"alive","first_appearance":"p.8","tags":["#character","#lead"]},
     """# Olive Oyl

Late thirties. Tall — nearly as tall as [[Popeye]] — black hair pulled back
painfully tight, a face that was beautiful before it learned not to be. Runs the
boarding house, [[The Oyl House]], on [[Marsh Street]].

**Not a cultist, but known to them and useful to them.** Her husband [[Roy Oyl]]
walked into the harbor; that same night [[Bluto Brutus]] made her the deal that
placed [[Swee'Pea]] on her porch four years later. She is the "outside household":
the boy is raised among the living so he tastes like the living when they take him.

She knew Popeye was the primary vessel when he walked in and did not warn him.
She is past apologizing for it. She is what saves Popeye; Popeye is what saves
her; the boy is what they cannot save.

## Defining lines

- "News doesn't travel. People do."
- "He's mine." (of Swee'Pea — not a yes)
- "I am not going to apologize for it."
- "He didn't have to take him. ... He took him anyway."

## Key scenes

- [[S08 - Meeting Olive]]
- [[S42 - The Cellar Confession (I)]]
- [[S43 - Roy on the Pier]]
- [[S44 - The Cellar Confession (II)]]
- [[S79 - The Cabin Doorway]]

## Related

- [[Popeye]] · [[Swee'Pea]] · [[Roy Oyl]] · [[Bluto Brutus]] · [[Poppy Pappy]]

#character #lead #act-one #act-two #act-three
"""),
    ("Swee'Pea", {"type":"character","role":"lead","age":"6-7","status":"alive / taken","first_appearance":"p.8","tags":["#character","#lead","#vessel"]},
     """# Swee'Pea

A silent boy of six or seven. Pale, dark-haired, enormous eyes, the unblinking
attention of a cat watching a bird. Raised by [[Olive Oyl]], who is not his mother
by birth.

**The cult's backup vessel** — bred for it, one made every generation when the
line runs thin. The mother is chosen, gives him over, and walks into the harbor;
the boy is placed with an outside household. He is only used if the **primary**
([[Popeye]]) is not.

Draws a [[The Spiral|spiral]] whose loops don't behave the way a spiral should.
Never speaks in the entire film. Goes to [[Bluto Brutus]] without resisting in the
plaza — *recognition, not capture.* At dawn his eyes catch the light wrong: the
same [[The Green Light|green wet]] that was in the church, in Bluto, in
[[The Sleeper]]. He smiles like a man recognizing an old friend.

## Function

The thing Popeye and Olive carry out alive — and the film's final dread. They
saved the boy; they did not save what is behind his eyes.

## Key scenes

- [[S18 - The Spiral]]
- [[S50 - The Ambush]]
- [[S56 - Bluto Takes the Boy]]
- [[S80 - Dawn (Swee'Pea's Eyes)]]

## Related

- [[Olive Oyl]] · [[Popeye]] · [[Bluto Brutus]] · [[Eugene]] · [[The Sleeper]]

#character #lead #vessel #act-one #act-two #act-three
"""),
    ("Bluto Brutus", {"type":"character","role":"antagonist","age":"50s","status":"dead","first_appearance":"p.1 / p.21","tags":["#character","#antagonist"]},
     """# Bluto Brutus

Harbormaster of [[Innsbrook]]. Six and a half feet, three hundred pounds, black
beard, a smile that is wide and warm and never reaches the eyes. The cult's
priest. As **Young Bluto** aboard the [[The Margaret Anne|Margaret Anne]] in 1912
he smiled at the thing under the hull — *"He's been waiting for me"* — and has
been [[The Sleeper]]'s ever since. His first act in the film is to **usher**: he
offers to help [[Poppy Pappy|Young Pappy]] off with his boots — *"Let me help ya
with yer boots"* — and squares the captain's boots into the row. The job he will
do for the next twenty years, in one line. See [[How the Sleeper Takes]].

Fed by the cult for thirty years, which makes him faster and stronger than a man.
He reeled [[Popeye]] to Innsbrook over a year using [[Poppy Pappy]] as bait, wrote
the letter Pappy never wrote, and made [[Olive Oyl]] her deal on the pier the
night [[Roy Oyl]] drowned.

## Function

The hand behind the trap. Officiates [[The Rite]] over [[Swee'Pea]], fights Popeye
in the church, and dies smiling — *"You're too late, sailor. He's already
waking"* — believing he won. He may be right.

## Defining lines

- "He's been waiting for me." (1912)
- "Let me help ya with yer boots." (1912)
- "Didn't you?" (re: "didn't say he was my father")
- "The recipe doesn't last, does it. ... your three minutes are nearly up."
- "You're too late, sailor. He's already waking."

## The taunt

In the church he tells Popeye the man in the cell was never really his father —
"Innsbrook wearing your father's face." Treated as psychological warfare, not
fact; Popeye rejects it. See [[Continuity & Open Questions]].

## Key scenes

- [[S01 - The Margaret Anne, 1912]]
- [[S22 - Bluto Brutus]]
- [[S43 - Roy on the Pier]]
- [[S56 - Bluto Takes the Boy]]
- [[S64 - Popeye and Bluto]]
- [[S65 - The Pew]]

## Related

- [[Popeye]] · [[Olive Oyl]] · [[Swee'Pea]] · [[Poppy Pappy]] · [[The Sleeper]] · [[The Captain]]

#character #antagonist #act-one #act-two #act-three
"""),
    ("J. Wellington Wimpy", {"type":"character","role":"supporting","age":"40s","status":"dead","first_appearance":"p.11","tags":["#character","#supporting"]},
     """# J. Wellington Wimpy

A round man in a too-small bowler with a face like a deflated balloon. Eats
chowder at [[Rough's Chowder House]] like a religious act and offers information
for the price of one hamburger, payable Tuesday. Sardonic, frightened, and the
only person in [[Innsbrook]] who tells [[Popeye]] anything true for free.

Has a brother — [[George]] — in [[Innsbrook Asylum]], a sister in the rectory, and
a wife he doesn't let himself remember. Knows the secret of the asylum: the roof
[[The Bell|bell]] that, when rung, calls every cultist up the bluff and empties
everything else for ten or twelve minutes. He has not had the spine to ring it
himself in twelve years.

## Function

The plant and the sacrifice. Gives Popeye the bell plan, then follows on foot and
rings it himself so Popeye can escape with Pappy. Sees [[The Sleeper]] rise from
the asylum roof and dies of recognition — *"Tuesday"* — before the cultists can
touch him.

## Defining lines

- "...payable Tuesday." / "It's Tuesday." / "Then payable a week from Tuesday."
- "Because I don't think they let you." (leave)
- "The kindest thing you can do for me ... is to not look back."
- "Tuesday."

## Key scenes

- [[S11 - Wimpy and the Hamburger]]
- [[S29 - The Bell (Wimpy's Plan)]]
- [[S39 - Wimpy at the Bell]]
- [[S51 - Wimpy's Death]]

## Related

- [[Popeye]] · [[George]] · [[The Bell]] · [[The Sleeper]]

#character #supporting #act-one #act-two
"""),
    ("Grandma Popeye", {"type":"character","role":"supporting","status":"dead (pre-film)","first_appearance":"p.5","tags":["#character","#flashback"]},
     """# Grandma Popeye

"Nana." Eighty if she's a day, hands like bird feet, the grip of a woman who used
to gut fish. [[Popeye]]'s grandmother, who raised him after his mother died and
[[Poppy Pappy]] was gone. Seen only on her deathbed.

Keeper of the family's inheritance: [[The Tin]] and [[The Leaf]], passed mother to
child back to a victory on [[The Aegean]]. She gives Popeye the tin, the rule
(*you eat it when ya can't no more*), the warning (*don't ask its name; naming is
calling*), and the instruction that becomes the film's spine.

## Defining lines

- "The kind where it ain't dead. Just turned away."
- "You eat it when ya can't no more."
- "They had each other. That was most of it."
- "You find somebody, boy. 'Fore it finds you. Don't fight it alone."

## Key scenes

- [[S06 - Nana's Deathbed]]

## Related

- [[Popeye]] · [[The Tin]] · [[The Leaf]] · [[The Bloodline]] · [[The Aegean]]

#character #supporting #flashback #act-one
"""),
    ("Castor", {"type":"character","role":"supporting","age":"40s","status":"alive","first_appearance":"p.3","tags":["#character","#supporting"]},
     """# Castor

A dockhand on the [[Innsbrook Harbor|Innsbrook wharf]]. Forties, hollow-cheeked,
skin too pale for a man who works outside. Denies knowing [[Poppy Pappy]] by name
before he is told the name, then follows [[Popeye]] into [[The Alley off the Wharf]]
and tells him the truth: the asylum, the coal chute with the bad lock, and that
*the father is the bait.* "A man who used to have a brother."

## Defining lines

- "You weren't drawn here by your father, sailor. You were drawn here. Your father is the bait."
- "The reason is the hook."
- "A man who used to have a brother."

## Key scenes

- [[S04 - Innsbrook Harbor]]
- [[S24 - Castor in the Alley]]

## Related

- [[Popeye]] · [[Poppy Pappy]] · [[Innsbrook Asylum]]

#character #supporting #act-one
"""),
    ("George", {"type":"character","role":"minor","status":"broken (alive)","first_appearance":"p.35","tags":["#character","#minor","#asylum"]},
     """# George

[[J. Wellington Wimpy|Wimpy]]'s brother, in **Cell Four** of [[Innsbrook Asylum]].
A former clerk who never could stop writing things down — *"he had a ledger for
the ledgers."* That compulsion is how Popeye is told to know him: *if his hand is
moving, that's George.*

His eyes already hold the [[The Green Light|green wet]] — they are the cult's now —
but the mouth is still his, and mouths one word through the grate: **help.** His
hand keeps writing on a single sheet gone solid black.

## Key scenes

- [[S33 - The Lower Corridor]]

## Related

- [[J. Wellington Wimpy]] · [[Innsbrook Asylum]] · [[The Green Light]]

#character #minor #asylum #act-two
"""),
    ("Roy Oyl", {"type":"character","role":"minor","status":"dead (1919)","first_appearance":"p.49","tags":["#character","#minor","#flashback"]},
     """# Roy Oyl

[[Olive Oyl]]'s husband. A fisherman with hands and a face still capable of
softness. [[The Sleeper]] had been calling him since he was twelve. One summer
night, **barefoot**, he walked off the end of [[The Long Pier]] — *like a man
walking down a stair he could see and she could not* — with no splash. The bare
feet are the [[How the Sleeper Takes|boots rule]] paying off: the taken go unshod
and willing. That same night Bluto made Olive her deal.

## Defining lines

- "He's been calling me, Liv."
- "You'll get a boy. After. ... You'll know what to do."

## Key scenes

- [[S43 - Roy on the Pier]]

## Related

- [[Olive Oyl]] · [[Bluto Brutus]] · [[The Sleeper]] · [[The Long Pier]] · [[How the Sleeper Takes]]

#character #minor #flashback #act-two
"""),
    ("The Captain", {"type":"character","role":"minor","status":"taken (1912)","first_appearance":"p.1","tags":["#character","#minor","#flashback"]},
     """# The Captain

Master of the [[The Margaret Anne|Margaret Anne]] in the 1912 prologue. Sixty,
oilskin coat, no dialogue. He comes up from belowdecks **barefoot**, his boots
held by the laces like a brace of birds, walks past the two young sailors without
seeing them, sets the boots in a squared row beside his crew's, and steps off the
stern. *There is no splash.*

The film's first demonstration of [[How the Sleeper Takes]]: the taken go neatly,
willingly, undressed of their boots, and quietly. He is not killed and not dragged
— he *answers.* Cast for the walk: unhurried, settled, a man finishing a chore.
The horror is the calm.

## Key scenes

- [[S01 - The Margaret Anne, 1912]]

## Related

- [[The Margaret Anne]] · [[How the Sleeper Takes]] · [[The Boots]] · [[Bluto Brutus]] · [[Poppy Pappy]]

#character #minor #flashback #act-one
"""),
    ("Eugene", {"type":"character","role":"enigma","status":"present throughout","first_appearance":"p.16","tags":["#character","#creature","#enigma"]},
     """# Eugene

A small thing the size of a fox kit. Yellow-furred in a wrong, over-saturated way —
*a color applied rather than grown.* Four legs, or five; joints no mammal has;
eyes set too far apart, matte black, reflecting nothing. Tilts its head a
half-second too late, as if following an instruction the body received first.

Says exactly one word, in Act One, once: **"Jeep."** It is the worst sound Popeye
has ever heard.

Appears at the margin of every horror — on the wardrobe, beside [[Swee'Pea]]
during [[Poppy Pappy|Pappy]]'s death, at the church threshold, on the broken
bowsprit at dawn. Never explained, never aligned. Whether it could have stopped
Bluto taking the boy, and chose not to, has no answer. See [[What Is Eugene]].

## Key scenes

- [[S14 - Eugene on the Wardrobe]]
- [[S54 - Pappy's Fight]]
- [[S57 - Eugene at the Threshold]]
- [[S80 - Dawn (Swee'Pea's Eyes)]]

## Related

- [[Swee'Pea]] · [[Poppy Pappy]] · [[The Sleeper]] · [[What Is Eugene]]

#character #creature #enigma #act-one #act-two #act-three
"""),
    ("The Sleeper", {"type":"character","role":"antagonist","status":"wounded, not killed","first_appearance":"p.1","tags":["#character","#cosmic"]},
     """# The Sleeper

The cosmic entity. Never named in dialogue — the cult calls Him *the Sleeper* or
*Him*; naming a thing like that is the same as calling it (see [[Naming Is Calling]]).
Title shorthand: Cthulhu.

It does not seize bodies; it **calls**, and the called come willingly — they take
their boots off and walk into the sea without a splash (see [[How the Sleeper Takes]]).
Felt before seen: a swell wider than the [[The Margaret Anne|Margaret Anne]] in
1912; a continent-shaped shadow passing behind the stars; the [[The Fold|fold]]
that bends [[Innsbrook]]'s streets. Rises from [[Innsbrook Harbor]] in fragments —
limbs the size of shorelines, not a matched pair; a dome of a head; eyes whose
count changes every cut, full of the same [[The Green Light|green light]] that
marks the possessed.

[[Popeye]] rams the [[The Hesperus|Hesperus]] into it mid-rise and the mainmast
impales the dome. It screams — *a sound a geometry makes when geometry is wounded* —
and withdraws. Not dead. Turned away. *"Not tonight."*

## Key scenes

- [[S01 - The Margaret Anne, 1912]]
- [[S02 - The Whaleboat]]
- [[S51 - Wimpy's Death]]
- [[S72 - Cthulhu Rises]]
- [[S76 - The Ramming]]

## Related

- [[Bluto Brutus]] · [[Swee'Pea]] · [[The Rite]] · [[The Green Light]] · [[Naming Is Calling]] · [[How the Sleeper Takes]]

#character #cosmic #act-one #act-two #act-three
"""),
    ("The Orderlies", {"type":"character","role":"minor","status":"enforcement","first_appearance":"p.27","tags":["#character","#minor","#asylum"]},
     """# The Orderlies

Asylum staff at [[Innsbrook Asylum]]. Six and a half feet, skin the color of paper
left in water, necks wider than their heads, too many teeth arranged wrong. They
take blows that should kill and keep coming, laughing. The first turns [[Popeye]]
away at the gate, then corners him and [[Poppy Pappy|Pappy]] in the corridor and
goes down to a chamber pot.

## Key scenes

- [[S27 - The Asylum Gate]]
- [[S35 - The Orderly Fight]]

## Related

- [[Innsbrook Asylum]] · [[Popeye]]

#character #minor #asylum #act-two
"""),
    ("The Lead Cultist", {"type":"character","role":"minor","status":"dead","first_appearance":"p.65","tags":["#character","#minor"]},
     """# The Lead Cultist

The third and last cultist [[Poppy Pappy]] kills in the plaza. Taller than the
others, robe heavier; a voice that is wet and layered, more than one set of vocal
cords. When the hood falls back the face is almost a man's — but the jaw is
unhinged in two places and there are teeth where teeth shouldn't be. Lifts Pappy
one-handed — *"The blood. The blood is enough."* — and takes a folding knife under
the jaw for it.

## Key scenes

- [[S54 - Pappy's Fight]]

## Related

- [[Poppy Pappy]] · [[The Rite]]

#character #minor #act-two
"""),
    ("Woman on the Stoop", {"type":"character","role":"minor","status":"alive","first_appearance":"p.4","tags":["#character","#minor"]},
     """# Woman on the Stoop

A woman sweeping a stoop on [[Main Street]] who stops to ask [[Popeye]] if he's
lost. The first acknowledgment that the town sees what's happening and keeps
sweeping. Part of the thread that makes the cult the town and the town
whole (see [[The Cult Is the Town]]).

## Defining line

- "Most folks who come up this street are."

## Key scenes

- [[S05 - Up Main Street]]

## Related

- [[Popeye]] · [[The Cult Is the Town]]

#character #minor #act-one
"""),
    ("The Waitress", {"type":"character","role":"minor","status":"alive","first_appearance":"p.11","tags":["#character","#minor"]},
     """# The Waitress

Works the counter at [[Rough's Chowder House]]. Late fifties, hair pinned tight, an
old rust-colored stain on her apron. Slides [[Popeye]] water without being asked
and never speaks. When he pays, she covers his coins with her hand and looks at him
with the one unguarded thing in [[Innsbrook]]: **pity.**

## Key scenes

- [[S11 - Wimpy and the Hamburger]]
- [[S29 - The Bell (Wimpy's Plan)]]

## Related

- [[Popeye]] · [[The Cult Is the Town]]

#character #minor #act-one #act-two
"""),
    ("The Cook", {"type":"character","role":"minor","status":"unseen","first_appearance":"p.10","tags":["#character","#minor"]},
     """# The Cook

The unseen cook at [[Rough's Chowder House]], behind the partition, hammering at
something. We never see a face. The hands that slide plates onto the counter have
**too many knuckles.** The beef, [[J. Wellington Wimpy|Wimpy]] insists, is the only
thing in town he is sure of.

## Key scenes

- [[S11 - Wimpy and the Hamburger]]

## Related

- [[Rough's Chowder House]] · [[J. Wellington Wimpy]]

#character #minor #act-one
"""),
    ("The Clerk", {"type":"character","role":"minor","status":"alive","first_appearance":"p.21","tags":["#character","#minor"]},
     """# The Clerk

The young clerk in [[The Harbormaster's Office]], same fish-pale skin as [[Castor]].
Tries to wait [[Popeye]] out, fails, fetches [[Bluto Brutus]].

## Key scenes

- [[S21 - Waiting on Bluto]]

## Related

- [[Bluto Brutus]] · [[The Harbormaster's Office]]

#character #minor #act-one
"""),
    ("Cell One Man", {"type":"character","role":"minor","status":"broken","first_appearance":"p.34","tags":["#character","#minor","#asylum"]},
     """# Cell One Man

In **Cell One** of [[Innsbrook Asylum]]: a man in a gown standing in the corner,
face to the wall, so long his feet have left a dark patch on the stone. One of
[[The Broken]].

## Key scenes

- [[S33 - The Lower Corridor]]

## Related

- [[Innsbrook Asylum]] · [[The Broken]]

#character #minor #asylum #act-two
"""),
    ("Cell Two Woman", {"type":"character","role":"minor","status":"broken","first_appearance":"p.34","tags":["#character","#minor","#asylum"]},
     """# Cell Two Woman

In **Cell Two** of [[Innsbrook Asylum]]: a woman drawing [[The Spiral|spirals]] on
the wall with her own fingernail — hundreds, layered, the newest wet. The same
figure [[Swee'Pea]] draws. One of [[The Broken]].

## Key scenes

- [[S33 - The Lower Corridor]]

## Related

- [[Innsbrook Asylum]] · [[The Spiral]] · [[Swee'Pea]] · [[The Broken]]

#character #minor #asylum #act-two
"""),
    ("Cell Six Woman", {"type":"character","role":"minor","status":"holding","first_appearance":"p.35","tags":["#character","#minor","#asylum"]},
     """# Cell Six Woman

In **Cell Six** of [[Innsbrook Asylum]]: a woman of sixty-odd, hair uncut, sitting
perfectly straight, reciting a silent liturgy so worn it no longer needs thought.
Her eyes are **still hers** — not the [[The Green Light|green wet]] of the
possessed. She gives [[Popeye]] a small two-fingered gesture: *keep going.* The
clearest of the additions acknowledging the town's women. See
[[The Cult Is the Town]].

## Key scenes

- [[S33 - The Lower Corridor]]

## Related

- [[Innsbrook Asylum]] · [[The Cult Is the Town]] · [[The Broken]]

#character #minor #asylum #act-two
"""),
]
for name, frontmatter, body in characters:
    write(f"Characters/{name}.md", fm(frontmatter) + body)

# ===========================================================================
# PLACES
# ===========================================================================
places = [
    ("Innsbrook", {"type":"place","status":"the setting","tags":["#place","#hub"]},
     """# Innsbrook

A small New England fishing port built crooked into a hillside. Massachusetts,
October 1932. Wharves blackened with age, warehouses leaning on each other, a
steeple with [[The Wrong Cross|the wrong cross]] at the top.

Wrong before [[Popeye]] sets foot in it: water too still, gulls that scream and cut
off, streets that bend so you can't see the end of either. The wrongness thickens
as [[The Sleeper]] nears, until the town is literally folding (see [[The Fold]]).

The town **is** the cult — men and women, old and young, the whole place. You
cannot leave by land. See [[The Cult Is the Town]].

## Locations within

- [[Innsbrook Harbor]] · [[The Long Pier]] · [[Main Street]] · [[Marsh Street]]
- [[The Oyl House]] · [[Rough's Chowder House]] · [[The Harbormaster's Office]]
- [[The Wharf Warehouse]] · [[The Church of Innsbrook]] · [[Innsbrook Asylum]]
- [[Bluff Road]] · [[The Alley off the Wharf]] · [[The Service Alley]] · [[The Plaza]]

#place #hub #act-one #act-two #act-three
"""),
    ("The Margaret Anne", {"type":"place","status":"1912 flashback","tags":["#place","#flashback","#vessel-ship"]},
     """# The Margaret Anne

A whaling ship on the North Atlantic, 1912. Engines stopped, captain not come up,
two young whalers at the rail when [[The Sleeper]] passes under the hull — the swell
wider than the ship, the lantern flame bending toward it. The [[The Captain|captain]]
comes up barefoot and steps off the stern with no splash; a row of the crew's boots
is already squared along the rail. [[Bluto Brutus|Young Bluto]] smiles and offers to
help [[Poppy Pappy|Young Pappy]] off with his boots. Pappy escapes not into the sea
but in [[S02 - The Whaleboat|a whaleboat]]. The film's opening, its visual contract, and
its first lesson in [[How the Sleeper Takes]].

## Key scenes

- [[S01 - The Margaret Anne, 1912]]
- [[S02 - The Whaleboat]]

## Related

- [[Poppy Pappy]] · [[Bluto Brutus]] · [[The Captain]] · [[The Sleeper]] · [[The Boots]]

#place #flashback #act-one
"""),
    ("Innsbrook Harbor", {"type":"place","status":"active","tags":["#place"]},
     """# Innsbrook Harbor

Fog rises off it like the harbor is exhaling. The water is too still. Where
[[Popeye]] rows in, where [[Roy Oyl]] walked off [[The Long Pier]] without a
splash, and where [[The Sleeper]] finally rises in fragments. After the ramming the
kneeling cultists on the wharf fall face-down into it as one.

## Key scenes

- [[S04 - Innsbrook Harbor]]
- [[S71 - Pulling Away]]
- [[S72 - Cthulhu Rises]]

## Related

- [[Innsbrook]] · [[The Long Pier]] · [[The Sleeper]] · [[The Hesperus]]

#place #act-one #act-three
"""),
    ("The Long Pier", {"type":"place","status":"active","tags":["#place"]},
     """# The Long Pier

Where [[Popeye]] ties off on arrival, where [[Roy Oyl]] stepped off the end in 1919
and [[Bluto Brutus]] made [[Olive Oyl]] her deal, and where [[The Hesperus]] is
moored at the far end. The escape route in Act Three runs its length while the
chant behind turns from triumph to plea.

## Key scenes

- [[S43 - Roy on the Pier]]
- [[S69 - The Long Pier]]
- [[S70 - The Hesperus]]

## Related

- [[Innsbrook Harbor]] · [[Roy Oyl]] · [[The Hesperus]] · [[Bluto Brutus]]

#place #act-one #act-two #act-three
"""),
    ("Main Street", {"type":"place","status":"active","tags":["#place"]},
     """# Main Street

The wrong-shaped main street and square of [[Innsbrook]]: second stories wider than
firsts, a street that bends so neither end sees the other, curtains that move and
faces that vanish when looked at directly. Where the [[Woman on the Stoop]] asks if
Popeye is lost and [[The Wrong Cross]] first registers.

## Key scenes

- [[S05 - Up Main Street]]
- [[S10 - Rough's, From the Square]]
- [[S28 - Back to the Square]]

## Related

- [[Innsbrook]] · [[Woman on the Stoop]] · [[The Wrong Cross]]

#place #act-one #act-two
"""),
    ("Marsh Street", {"type":"place","status":"active","tags":["#place"]},
     """# Marsh Street

The street the [[The Oyl House|boarding house]] stands on. Where [[Popeye]] watches
the hooded [[The Cult Is the Town|procession]] come out of the cellar door and
counts [[Olive Oyl]] walking with them as the thirty-first figure.

## Key scenes

- [[S07 - The Oyl House Door]]
- [[S15 - The Procession]]
- [[S41 - Back to Marsh Street]]

## Related

- [[The Oyl House]] · [[Olive Oyl]] · [[The Cult Is the Town]]

#place #act-one #act-two
"""),
    ("The Oyl House", {"type":"place","status":"active","tags":["#place","#hub"]},
     """# The Oyl House

[[Olive Oyl]]'s boarding house on [[Marsh Street]] — three stories of clapboard that
was white once, second-floor shutters all closed. Smells of woodsmoke and something
green and faintly briny, like the sea but wrong.

Rooms within: the **foyer** (meeting Olive); **Popeye's room** (the scratched door,
[[Eugene]] on the wardrobe, the hatch under the rug); the **dining room** (two
suppers); and the **cellar** — a hidden, provisioned space with a heavy back door
where Olive hides the sick and makes her confession.

## Key scenes

- [[S08 - Meeting Olive]]
- [[S09 - The Scratched Door]]
- [[S14 - Eugene on the Wardrobe]]
- [[S42 - The Cellar Confession (I)]]
- [[S44 - The Cellar Confession (II)]]

## Related

- [[Olive Oyl]] · [[Swee'Pea]] · [[Eugene]] · [[Marsh Street]]

#place #hub #act-one #act-two
"""),
    ("Rough's Chowder House", {"type":"place","status":"active","tags":["#place"]},
     """# Rough's Chowder House

A counter with six stools off the square. *ROUGH'S CHOWDER — BEST ON THE COAST —
CASH ONLY.* [[J. Wellington Wimpy|Wimpy]]'s post; the [[The Waitress|waitress]]'s
counter; the [[The Cook|unseen cook]]'s too-many-knuckled hands. The chowder is
potatoes and salt pork — *don't eat the fish.* Where Popeye gets the truth about
[[Innsbrook Asylum|the asylum]] and [[The Bell|the bell]].

## Key scenes

- [[S11 - Wimpy and the Hamburger]]
- [[S29 - The Bell (Wimpy's Plan)]]

## Related

- [[J. Wellington Wimpy]] · [[The Waitress]] · [[The Cook]]

#place #act-one #act-two
"""),
    ("The Harbormaster's Office", {"type":"place","status":"active","tags":["#place"]},
     """# The Harbormaster's Office

A two-story building at the end of the wharf, bigger than it needs to be, the only
freshly painted building in town. *HARBORMASTER — B. BRUTUS.* The inner office is
hung with deep-water charts of places no one charts. [[Bluto Brutus]]'s seat of
power, where he and [[Popeye]] first take each other's measure.

## Key scenes

- [[S20 - The Harbormaster's Office]]
- [[S21 - Waiting on Bluto]]
- [[S22 - Bluto Brutus]]

## Related

- [[Bluto Brutus]] · [[The Clerk]]

#place #act-one
"""),
    ("The Alley off the Wharf", {"type":"place","status":"active","tags":["#place"]},
     """# The Alley off the Wharf

A narrow alley between two warehouses where [[Popeye]] lets himself be followed,
corners [[Castor]], and learns he is the one being drawn — *the father is the bait* —
and the way into [[Innsbrook Asylum]]. On his way back out he finds the side door of
[[The Wharf Warehouse]] ajar.

## Key scenes

- [[S24 - Castor in the Alley]]
- [[S26 - Back Down the Alley]]

## Related

- [[Castor]] · [[Innsbrook Asylum]] · [[The Wharf Warehouse]]

#place #act-one
"""),
    ("The Wharf Warehouse", {"type":"place","status":"active","tags":["#place"]},
     """# The Wharf Warehouse

A warehouse off [[The Alley off the Wharf]] whose side door stands ajar, padlock
open. Inside are not nets or barrels but **boots** — bins and heaps of them,
hundreds of pairs across decades of styles, every pair tied carefully at the laces.
The back heaps wear dust; the front ones don't. [[Popeye]] picks up a child's boot,
turns it once, sets it back exactly. He doesn't understand it; he knows it's a
*count* of something. The audience, who saw the row of boots on the
[[The Margaret Anne|Margaret Anne]], understands exactly. The pay on the
[[The Boots|boots motif]]; the dramatic irony Popeye never resolves.

## Key scenes

- [[S25 - The Warehouse of Boots]]

## Related

- [[The Boots]] · [[How the Sleeper Takes]] · [[The Margaret Anne]] · [[The Alley off the Wharf]]

#place #act-one
"""),
    ("Bluff Road", {"type":"place","status":"active","tags":["#place"]},
     """# Bluff Road

The road that climbs out of town to [[Innsbrook Asylum]], the sea hundreds of feet
below. Past the fork the trees lean wrong — every trunk pulled toward the same point
up the road. When [[The Bell|the bell]] rings, this road fills with a river of robes
running uphill, leaving the town empty.

## Key scenes

- [[S27 - The Asylum Gate]]
- [[S38 - The Doors Open]]
- [[S40 - The River of Robes]]

## Related

- [[Innsbrook Asylum]] · [[The Bell]] · [[The Fold]]

#place #act-two
"""),
    ("Innsbrook Asylum", {"type":"place","status":"active","tags":["#place","#hub","#asylum"]},
     """# Innsbrook Asylum

*INNSBROOK SANATORIUM — NO ADMITTANCE WITHOUT WRITTEN ORDER.* Three stories of
granite black with age, set into the bluff like it grew there. Run by
[[The Orderlies]]. Its real purpose is not care: it is where the cult **breaks**
people into vessels usable or not (see [[The Asylum's Purpose]]).

Ways in and out: a coal chute on the north side with a bad lock; the coal cellar;
the long lower corridor of cells; the roof, with [[The Bell|the bell]].

### The cells (lower corridor)

- **Cell One** — [[Cell One Man]], standing, dark patch on the stone.
- **Cell Two** — [[Cell Two Woman]], [[The Spiral|spirals]] in fingernail.
- **Cell Three** — empty, a long smear leading out.
- **Cell Four** — [[George]], writing, eyes already theirs.
- **Cell Five** — wrong-shape cell; the far corner farther than the cell is deep;
  whatever was here got out *through the corner.* See [[The Fold]].
- **Cell Six** — [[Cell Six Woman]], silent liturgy, eyes still hers.
- **End cell** — [[Poppy Pappy]].

## Key scenes

- [[S27 - The Asylum Gate]]
- [[S33 - The Lower Corridor]]
- [[S34 - Pappy's Cell]]
- [[S35 - The Orderly Fight]]
- [[S39 - Wimpy at the Bell]]

## Related

- [[Poppy Pappy]] · [[George]] · [[The Orderlies]] · [[The Bell]] · [[The Asylum's Purpose]]

#place #hub #asylum #act-two
"""),
    ("The Service Alley", {"type":"place","status":"active","tags":["#place","#fold"]},
     """# The Service Alley

The narrow passage running the length of the wharf behind the warehouses — the
escape route from [[The Oyl House]] to [[The Long Pier]]. Smells of fish, rot, and
the green-briny wrongness. A cat crosses itself with its paw here (*"Don't look at
the cats"*); a cultist kneels eating a live gull.

Deeper in it becomes [[The Fold]]: the walls lean together until the sky is a
hand-wide strip, the alley bends so the way back is impossibly to the left, and the
turn itself is the door. The site of the six-cultist ambush.

## Key scenes

- [[S46 - The Service Alley]]
- [[S47 - The Gull-Eater]]
- [[S48 - The Leaning Walls]]
- [[S49 - The Fold]]
- [[S50 - The Ambush]]

## Related

- [[The Fold]] · [[The Angle Is the Door]] · [[The Plaza]]

#place #fold #act-two #act-three
"""),
    ("The Plaza", {"type":"place","status":"active","tags":["#place"]},
     """# The Plaza

The small cobbled plaza at the head of [[The Long Pier]] where [[The Service Alley|the
fold]] spills out, fifty feet from the doors of [[The Church of Innsbrook]]. Where
[[Poppy Pappy]] makes his stand and dies killing three, [[Bluto Brutus]] takes
[[Swee'Pea]] by the hand, and [[Eugene]] sits at the church threshold to watch.

## Key scenes

- [[S53 - The Plaza, Three Cultists]]
- [[S54 - Pappy's Fight]]
- [[S55 - Made It Three]]
- [[S56 - Bluto Takes the Boy]]
- [[S60 - Pappy in the Plaza]]

## Related

- [[The Church of Innsbrook]] · [[Poppy Pappy]] · [[Eugene]]

#place #act-two #act-three
"""),
    ("The Church of Innsbrook", {"type":"place","status":"active","tags":["#place","#hub"]},
     """# The Church of Innsbrook

The church on the square, marked by [[The Wrong Cross]]. Inside is bigger than
outside — the walls go up farther than the building allows and the ceiling is a dark
moving space, *the underside of a vast surface seen from below the waterline* (see
[[The Not-Ceiling]]). The altar is a single piece of wet-looking black material on
dry floor.

Where the whole town gathers for [[The Rite]] over [[Swee'Pea]], where [[Popeye]]
kills [[Bluto Brutus]], and where [[The Sleeper]] begins to come through.

## Key scenes

- [[S61 - Inside the Church]]
- [[S62 - Down the Center Aisle]]
- [[S64 - Popeye and Bluto]]
- [[S65 - The Pew]]
- [[S66 - The Not-Ceiling Opens]]

## Related

- [[The Rite]] · [[Bluto Brutus]] · [[Swee'Pea]] · [[The Not-Ceiling]] · [[The Wrong Cross]]

#place #hub #act-three
"""),
    ("The Hesperus", {"type":"place","status":"wrecked, afloat","tags":["#place","#vessel-ship"]},
     """# The Hesperus

A two-masted fishing schooner at the end of [[The Long Pier]]. Her owner died in the
spring and [[Bluto Brutus]] hadn't decided what to do with her; she's sound,
provisioned, sailed. The escape vessel. Her sails fill with a wind from no direction
— a wind from [[The Sleeper]].

[[Popeye]] rams her bowsprit into the rising entity; the mainmast snaps and impales
the dome. She ends broken-masted but afloat, drifting out the harbor mouth at dawn
with three souls aboard. Maybe four.

## Key scenes

- [[S70 - The Hesperus]]
- [[S76 - The Ramming]]
- [[S77 - The Wreck]]
- [[S80 - Dawn (Swee'Pea's Eyes)]]

## Related

- [[Popeye]] · [[Olive Oyl]] · [[Swee'Pea]] · [[The Sleeper]] · [[The Long Pier]]

#place #vessel-ship #act-three
"""),
    ("Popeye's Childhood Home", {"type":"place","status":"flashback (not in Innsbrook)","tags":["#place","#flashback"]},
     """# Popeye's Childhood Home

A small room with decades-faded wallpaper, elsewhere and earlier — not in
[[Innsbrook]]. The bedroom where [[Grandma Popeye]] dies and gives [[Popeye]]
[[The Tin]], the rule, the warning, and *find somebody, don't fight it alone.*

## Key scenes

- [[S06 - Nana's Deathbed]]

## Related

- [[Grandma Popeye]] · [[Popeye]] · [[The Tin]]

#place #flashback #act-one
"""),
]
for name, frontmatter, body in places:
    write(f"Places/{name}.md", fm(frontmatter) + body)

# ===========================================================================
# SCENES  (Pass 7 spine; 80 master scenes)
# ===========================================================================
A1, A2, A3 = "Act One", "Act Two", "Act Three"
scenes = [
    (1, A1, "The Margaret Anne, 1912", "EXT. NORTH ATLANTIC - NIGHT - 1912", "1",
     "The Margaret Anne", ["Poppy Pappy","Bluto Brutus","The Captain","The Sleeper"],
     "Fog with weight, a swinging lantern, two young whalers at the rail. The engines have stopped and the captain hasn't come up. A swell wider than the ship passes under the hull and the lantern flame bends toward it. Then the captain comes up barefoot, his boots held by the laces, and sets them in a squared row beside the crew's boots already lined along the rail. He steps off the stern — no splash. Young Bluto, lit from below, smiles, and tells Pappy he'll help him off with his boots; Pappy finds his own hands already at his laces and wrenches them away.",
     ['"He\'s been waiting for me."','"Let me help ya with yer boots."']),
    (2, A1, "The Whaleboat", "EXT. NORTH ATLANTIC - WHALEBOAT - CONTINUOUS", "3",
     "The Margaret Anne", ["Poppy Pappy","Bluto Brutus","The Sleeper"],
     "Pappy can't trust the deck, the sea, or his own hands — so he cuts a whaleboat loose from the davits and drops it with the only honest splash of the night, the first true sound. He rows. Beneath the boat the black water glows green and something cathedral-sized passes under him; he does not look down. Above, Bluto squares the captain's boots into the row and watches him go, still smiling. Cut to black; title card: TWENTY YEARS LATER.",
     ['(the splash — "loud, wooden, honest")']),
    (3, A1, "Popeye Rows In", "EXT. OPEN OCEAN - MORNING - 1932", "3",
     "Innsbrook Harbor", ["Popeye"],
     "1932. Popeye rows a dinghy through gray water with mechanical strength, the round outline of the tin in his shirt pocket — his father's escape, rhymed. He stops, listens: no gulls, no wind, no fish. He spits and rows on.", []),
    (4, A1, "Innsbrook Harbor", "EXT. INNSBROOK HARBOR - MORNING - CONTINUOUS", "4",
     "Innsbrook Harbor", ["Popeye","Castor"],
     "Innsbrook takes shape out of the fog, crooked into its hillside, the cross on the steeple already wrong. Popeye ties off and finds Castor at the dock, who denies knowing Pappy by name before the name is given, sends him to the Marsh Street boarding house, then hurries off down the wharf.",
     ['"Found ya."','"Don\'t know nobody by Pappy." / "Didn\'t tell ya his last name."']),
    (5, A1, "Up Main Street", "EXT. INNSBROOK - MAIN STREET - CONTINUOUS", "5",
     "Main Street", ["Popeye","Woman on the Stoop"],
     "The town is the wrong shape in ways you couldn't photograph. The Woman on the Stoop asks if he's lost. A gull screams and cuts off. He passes the church and sees the cross is not a cross — two beams at a wrong angle and a third short beam where none belongs — and touches the tin without taking it out.",
     ['"Most folks who come up this street are."']),
    (6, A1, "Nana's Deathbed", "INT. POPEYE'S CHILDHOOD HOME - BEDROOM - NIGHT - FLASHBACK", "6",
     "Popeye's Childhood Home", ["Popeye","Grandma Popeye"],
     "Flashback. Nana, dying, tells Popeye the family's secret: a victory by the sea generations back against a thing that should not be fought, won the only way you can — turned away, not killed. She names the lost, presses the tin into his hand, gives the rule and the warning, and the instruction. INSERT, inside the tin: one coiled green leaf.",
     ['"The kind where it ain\'t dead. Just turned away."','"They had each other. That was most of it."','"Don\'t fight it alone."']),
    (7, A1, "The Oyl House Door", "EXT. INNSBROOK - MARSH STREET - DAY - 1932", "8",
     "Marsh Street", ["Popeye"],
     "Still touching the tin without realizing it, Popeye stops at the hand-painted OYL HOUSE sign — three stories, all second-floor shutters closed — and knocks.", []),
    (8, A1, "Meeting Olive", "INT. OYL HOUSE - FOYER - CONTINUOUS", "8",
     "The Oyl House", ["Popeye","Olive Oyl","Swee'Pea"],
     "Olive opens the door already knowing he's the one off the dinghy. Swee'Pea stares from the stairs with a cat's attention. Popeye takes the week. Olive tells him to lock every door at night — the window, the closet, the hatch under the rug.",
     ['"News doesn\'t travel. People do."','"He\'s mine." (not a yes)','"Every lock."']),
    (9, A1, "The Scratched Door", "INT. OYL HOUSE - POPEYE'S ROOM - DAY - LATER", "10",
     "The Oyl House", ["Popeye"],
     "INSERT, the inside of the door: long fingernail gouges, some splintered outward, some crusted brown and old — something tried to claw out. He holds the tin in his palm and doesn't open it.",
     ['"Aw, Pappy. What\'d ya bring me into."']),
    (10, A1, "Rough's, From the Square", "EXT. INNSBROOK - SQUARE - LATE AFTERNOON", "11",
     "Main Street", ["Popeye"],
     "Popeye walks the watched-empty square and sees one customer eating in Rough's window with the focus of a religious act. He goes in.", []),
    (11, A1, "Wimpy and the Hamburger", "INT. ROUGH'S CHOWDER HOUSE - CONTINUOUS", "11",
     "Rough's Chowder House", ["Popeye","J. Wellington Wimpy","The Waitress","The Cook"],
     "Wimpy trades information for a hamburger payable Tuesday. He warns Popeye off the fish, flinches at the name Pappy, and points him up the hill to the place they put people when they stop being people. The unseen cook's hands have too many knuckles. As Popeye leaves, the waitress covers his coins and looks at him with the one unguarded thing in town: pity.",
     ['"...payable Tuesday." / "It\'s Tuesday." / "Then payable a week from Tuesday."','"Because I don\'t think they let you."']),
    (12, A1, "Dusk on the Square", "EXT. ROUGH'S CHOWDER HOUSE - DUSK", "15",
     "Main Street", ["Popeye"],
     "The light has gone strange, shadows pointing wrong. He doesn't go up the hill yet. Faces watch from second-floor windows and are gone when he looks straight at them.", []),
    (13, A1, "Supper at the Oyl House", "INT. OYL HOUSE - DINING ROOM - NIGHT", "15",
     "The Oyl House", ["Popeye","Olive Oyl","Swee'Pea"],
     "Over mutton, Popeye presses gently on whether the boy is Olive's by birth. She gives the same flat 'He's mine,' then tells the partial truth: the boy's mother left him on her porch four years ago and walked into the harbor that night. Popeye, raised by his own grandmother, knows when 'mine' is being used differently.",
     ['"He yer boy by birth, Mrs. Oyl?" / "Miss."','"Eat your supper, Mr. Popeye." / "Just Popeye."']),
    (14, A1, "Eugene on the Wardrobe", "INT. OYL HOUSE - POPEYE'S ROOM - LATE NIGHT", "17",
     "The Oyl House", ["Popeye","Eugene"],
     "Awake and listening, Popeye sees Eugene atop the wardrobe — yellow wrong, too-far eyes, joints no mammal has, a head-tilt half a second too late. It says one word and is the worst sound he's ever heard. A blink later the wardrobe is empty, a fading depression in the wood. Then chanting rises from below the foundation.",
     ['"Jeep."']),
    (15, A1, "The Procession", "EXT. MARSH STREET - NIGHT - POPEYE'S POV", "18",
     "Marsh Street", ["Popeye","Olive Oyl"],
     "From the window: a hooded procession, men and women of every age, coming out of the boarding house cellar carrying something wet on a board. Popeye counts twenty-eight, twenty-nine, thirty — and a thirty-first, unhooded: Olive, not a captive, walking with them.", []),
    (16, A1, "Locking the Doors", "INT. OYL HOUSE - POPEYE'S ROOM - CONTINUOUS", "19",
     "The Oyl House", ["Popeye"],
     "He holds the tin, says 'Not yet,' and puts it away. Checks the lock twice, finds and locks the brass-latched hatch under the rug, and sits against the door without sleeping.",
     ['"Not yet."']),
    (17, A1, "The Normal Morning", "INT. OYL HOUSE - POPEYE'S ROOM - MORNING", "20",
     "The Oyl House", ["Popeye"],
     "Sun, a normal street, women with baskets, a boy with a dog. The night could have been a dream, except Popeye doesn't dream — not since Nana died. He puts on his coat.", []),
    (18, A1, "The Spiral", "INT. OYL HOUSE - DINING ROOM - MORNING", "20",
     "The Oyl House", ["Popeye","Olive Oyl","Swee'Pea"],
     "Olive's hands shake pouring coffee. Swee'Pea draws a spiral whose loops won't behave; the closing loop lands like a door shutting. The boy looks at Popeye's coat pocket — at the tin — for a full count of three. Popeye leaves without eating.", []),
    (19, A1, "On the Porch", "EXT. OYL HOUSE - PORCH - CONTINUOUS", "21",
     "Marsh Street", ["Popeye"],
     "One second with his eyes closed, a touch of the tin, and into town.", []),
    (20, A1, "The Harbormaster's Office", "EXT. INNSBROOK - HARBORMASTER'S OFFICE - DAY", "21",
     "The Harbormaster's Office", ["Popeye"],
     "The only freshly painted building on the wharf, bigger than it needs to be: HARBORMASTER — B. BRUTUS. Popeye climbs the steps and goes in.", []),
    (21, A1, "Waiting on Bluto", "INT. HARBORMASTER'S OFFICE - CONTINUOUS", "22",
     "The Harbormaster's Office", ["Popeye","The Clerk"],
     "The fish-pale clerk tells him the harbormaster is busy. Popeye sits and refuses to leave until the clerk gives up and fetches Brutus.", []),
    (22, A1, "Bluto Brutus", "INT. HARBORMASTER'S INNER OFFICE - CONTINUOUS", "22",
     "The Harbormaster's Office", ["Popeye","Bluto Brutus"],
     "Bluto fills the room — the wide warm smile that never reaches the eyes, charts of uncharted deep water on the walls. He plays dumb about Pappy, lands on 'Looks like me. Older,' and warns Popeye to be kind to Olivia. He promises to ask after 'your father' — a word Popeye never used.",
     ['"You be kind to her, sailor."','"...about your father." / "Didn\'t say he was my father." / "Didn\'t you?"']),
    (23, A1, 'That\'s Him', "EXT. HARBORMASTER'S OFFICE - DAY - CONTINUOUS", "25",
     "The Harbormaster's Office", ["Popeye"],
     "Fifty feet from the steps Popeye stops without turning. He doesn't know how he knows. He knows.",
     ['"That\'s him."']),
    (24, A1, "Castor in the Alley", "EXT. INNSBROOK - ALLEY OFF THE WHARF - DAY", "25",
     "The Alley off the Wharf", ["Popeye","Castor"],
     "Popeye lets himself be followed, then corners Castor. The dockhand gives the asylum, the coal chute with the bad lock, and the harder truth: Popeye wasn't drawn by his father — he was drawn, and the father is the bait. The reason is always good. The reason is the hook.",
     ['"Your father is the bait."','"The reason is the hook."','"A man who used to have a brother."']),
    (25, A1, "The Warehouse of Boots", "INT. WHARF WAREHOUSE - CONTINUOUS", "26",
     "The Wharf Warehouse", ["Popeye"],
     "Heading back down the alley, Popeye finds a warehouse side door ajar, padlock open. Inside: not nets, not barrels — boots. Hundreds of pairs, decades of styles, every pair tied carefully at the laces, dust on the back heaps and none on the front. He picks up a child's boot, turns it once, sets it back exactly, and leaves the padlock as he found it. He doesn't know what he's looking at. He knows it's a count of something. The audience, who saw the row on the Margaret Anne, knows exactly.",
     ['"Yeah."']),
    (26, A1, "Back Down the Alley", "EXT. INNSBROOK - ALLEY OFF THE WHARF - CONTINUOUS", "27",
     "The Alley off the Wharf", ["Popeye"],
     "Popeye stands alone in the alley a long moment, hand in his pocket on the tin, then turns back toward town. END OF ACT ONE.", []),
    (27, A2, "The Asylum Gate", "EXT. INNSBROOK ASYLUM - GATE - LATE AFTERNOON", "28",
     "Innsbrook Asylum", ["Popeye","The Orderlies"],
     "After climbing the bluff road — past the fork where the trees lean wrong, every trunk pulled toward the same point — Popeye reaches the granite sanatorium. An orderly with too many wrong-arranged teeth turns him away: no visiting, no family. Figures are pressed, not standing, behind the barred windows. Popeye says all right and walks back.",
     ['"No visiting." / "Family." / "No family."']),
    (28, A2, "Back to the Square", "EXT. INNSBROOK - SQUARE - LATE AFTERNOON", "29",
     "Main Street", ["Popeye"],
     "Down off the bluff into the watched-empty square. He needs back into that asylum and needs to know more than he knows. He goes to Rough's.", []),
    (29, A2, "The Bell (Wimpy's Plan)", "INT. ROUGH'S CHOWDER HOUSE - LATE AFTERNOON", "29",
     "Rough's Chowder House", ["Popeye","J. Wellington Wimpy","The Waitress"],
     "Wimpy explains the trick of the asylum isn't the gate — it's the roof bell. Ring it and every cultist is bound to run uphill for ten or twelve minutes, leaving the wharf, the boarding houses, the harbormaster's office, and the church empty. He names his brother George and how to know him, declines Popeye's offer to take him, and asks only that Popeye not look back.",
     ['"You will have ten minutes. Maybe twelve."','"He never could stop writing things down."','"...not look back."']),
    (30, A2, "Watching the Asylum", "EXT. INNSBROOK - BLUFF ROAD - DUSK", "34",
     "Bluff Road", ["Popeye","The Orderlies"],
     "From behind a broken stretch of wall, Popeye clocks a second orderly dumping a bucket — the side door, the angle, the round-trip time — and settles in as the light fails.", []),
    (31, A2, "The Coal Chute", "EXT. INNSBROOK ASYLUM - NORTH SIDE - NIGHT", "35",
     "Innsbrook Asylum", ["Popeye"],
     "Granite full of handholds. He finds the coal chute, works the bad padlock open with the flat of his knife, and drops in.", []),
    (32, A2, "The Coal Cellar", "INT. INNSBROOK ASYLUM - COAL CELLAR - NIGHT", "35",
     "Innsbrook Asylum", ["Popeye"],
     "He lands in coal under one bare bulb, finds the far door ajar, and pushes through.", []),
    (33, A2, "The Lower Corridor", "INT. INNSBROOK ASYLUM - LOWER CORRIDOR - NIGHT", "35",
     "Innsbrook Asylum", ["Popeye","Cell One Man","Cell Two Woman","George","Cell Six Woman"],
     "A long stone corridor of cells, the shadows pointing wrong. INSERTS: Cell One, a man stood so long his feet stained the floor; Cell Two, a woman drawing wet spirals; Cell Three, empty with a smear leading out; Cell Four, George writing on one black-soaked page, eyes already theirs, mouth still his — 'help'; Cell Five, the wrong-shape cell whose far corner is farther than the cell is deep; Cell Six, a woman reciting silent liturgy whose eyes are still hers, gesturing 'keep going.' Then a familiar cadence stops him.",
     ['(George, mouthed) "help"']),
    (34, A2, "Pappy's Cell", "INT. PAPPY'S CELL - NIGHT", "37",
     "Innsbrook Asylum", ["Popeye","Poppy Pappy"],
     "Popeye gives his father a fingernail of the leaf. For a few minutes Pappy is sane: it's Bluto, theirs since 1912; the bloodline goes back to a marked victory on the Aegean and the mark passes to sons; the rite needs Popeye whole because Pappy is too broken to use. And the letter that brought Popeye here — Pappy never wrote it. 'Don't trust her.' Then the leaf fades and he drifts back to the angle.",
     ['"I did not write you a letter."','"Yer the only one left in the line that ain\'t [broken]."','"Don\'t trust her."']),
    (35, A2, "The Orderly Fight", "INT. INNSBROOK ASYLUM - LOWER CORRIDOR - NIGHT - CONTINUOUS", "41",
     "Innsbrook Asylum", ["Popeye","Poppy Pappy","The Orderlies"],
     "The gate orderly blocks the corridor and comes faster than his size allows, laughing through blows that should drop him. Popeye refuses the leaf — 'Not fer you' — and wins ugly: forehead, knee, and a chamber pot to the back of the skull three times. He lifts Pappy.",
     ['"Not fer you."']),
    (36, A2, "Out the Chute", "INT. INNSBROOK ASYLUM - COAL CELLAR - CONTINUOUS", "43",
     "Innsbrook Asylum", ["Popeye","Poppy Pappy"],
     "Popeye boosts Pappy up the chute and climbs after.", []),
    (37, A2, "The Moon, and Wimpy", "EXT. INNSBROOK ASYLUM - NORTH SIDE - NIGHT", "43",
     "Innsbrook Asylum", ["Popeye","Poppy Pappy","J. Wellington Wimpy"],
     "Outside, Pappy stares up: the air around the moon wavers and a continent-sized shape passes behind the stars for half a second. Popeye spots the roof bell. Then Wimpy arrives on foot, having run further than he has since 1919, takes the rope, and rings it himself — the not-doing turned out harder than the doing. He sends Popeye off.",
     ['"His eyes was already theirs, Wimpy. Hand was still his."','"...the not-doing is harder than the doing."','"GO."']),
    (38, A2, "The Doors Open", "EXT. BLUFF ROAD - DOWN - NIGHT", "46",
     "Bluff Road", ["Popeye","Poppy Pappy"],
     "Down in the town, doors open all at once; voices call commands, not chant; dozens of robed figures converge on the road up the bluff.", []),
    (39, A2, "Wimpy at the Bell", "EXT. ASYLUM - ROOFLINE BASE - NIGHT", "46",
     "Innsbrook Asylum", ["J. Wellington Wimpy","The Orderlies"],
     "Wimpy keeps pulling the bell as the orderlies round the building and the river of robes reaches the gate. They see him. They come. He pulls.", []),
    (40, A2, "The River of Robes", "EXT. BLUFF ROAD - HALFWAY DOWN - NIGHT", "47",
     "Bluff Road", ["Popeye","Poppy Pappy"],
     "From the brush, Popeye watches thirty or forty robes run uphill the wrong way, exactly as Wimpy said. He tells himself not to look back, waits them out, and cuts down toward the empty wharf.",
     ['"Don\'t look back."']),
    (41, A2, "Back to Marsh Street", "EXT. INNSBROOK - MARSH STREET - NIGHT", "47",
     "Marsh Street", ["Popeye","Poppy Pappy","Olive Oyl"],
     "They reach the boarding house. Olive opens the door like she's been waiting at it, sees Pappy, and reads it as confirmation, not surprise.",
     ['"Inside. Cellar. Now."']),
    (42, A2, "The Cellar Confession (I)", "INT. OYL HOUSE - CELLAR - NIGHT", "47",
     "The Oyl House", ["Popeye","Olive Oyl","Poppy Pappy","Swee'Pea"],
     "In the hidden cellar Swee'Pea is already waiting with water. Popeye lays out everything he's noticed — the cellar, the sick man moved fast and quiet, the silent boy, Olive in the procession — and she begins the truth: not one of them, but known and useful, unable to leave in nineteen years because of the boy. He's the town's, bred, the backup vessel; the mother gives him over and walks into the harbor; he's placed with an outside household to taste like the living.",
     ['"I am not one of them. ... But I am known to them. And I am useful to them."']),
    (43, A2, "Roy on the Pier", "EXT. INNSBROOK HARBOR - LONG PIER - NIGHT - FLASHBACK", "50",
     "The Long Pier", ["Olive Oyl","Roy Oyl","Bluto Brutus"],
     "Flashback, 1919. Young Olive runs barefoot onto the pier; her husband Roy — also barefoot, the boots rule paying off — has been called since he was twelve, and steps off the end like a man walking down a stair, no splash. Then Bluto comes down the pier with a lantern and makes the deal: a boy in four or five years, to raise and to give over — or a worse boy, and worse choices.",
     ['"He\'s been calling me, Liv."','"There will be a boy, Olivia. ... You will give him to me."']),
    (44, A2, "The Cellar Confession (II)", "INT. OYL HOUSE - CELLAR - NIGHT - PRESENT", "53",
     "The Oyl House", ["Popeye","Olive Oyl","Poppy Pappy","Swee'Pea"],
     "Olive finishes: by the time she knew it was real she had fed and held the boy and he was hers. The cult doesn't need him — he's backup; the primary is a man from a specific bloodline, and the man is Popeye. The harbormaster warned her two days before, said not to warn him. Popeye doesn't forgive, but defers it — 'be mad at ya later.' A second piece of leaf clears Pappy, who warns again against Olive and reveals she watched Bluto carry him through her parlor two years ago. The way out is the Hesperus. Pappy makes Popeye refuse to choose between him and the boy.",
     ['"The man is me." / "The man is you."','"...Be mad at ya later."','"...ya choose the boy." / "I ain\'t choosin\'."']),
    (45, A2, "The Side Alley", "EXT. OYL HOUSE - SIDE ALLEY - NIGHT", "58",
     "The Service Alley", ["Popeye","Olive Oyl","Poppy Pappy","Swee'Pea"],
     "The four of them come out the side door, Olive carrying Swee'Pea, Popeye holding Pappy up, keeping to the wall. Olive points them toward the service alley behind the warehouses.", []),
    (46, A2, "The Service Alley", "EXT. INNSBROOK - SERVICE ALLEY - NIGHT", "58",
     "The Service Alley", ["Popeye","Olive Oyl","Poppy Pappy","Swee'Pea"],
     "Single file through the fish-rot and green-briny dark. A cat crosses itself with its paw and walks away.",
     ['"Don\'t look at the cats."']),
    (47, A2, "The Gull-Eater", "EXT. SERVICE ALLEY - HALFWAY - NIGHT", "59",
     "The Service Alley", ["Popeye","Olive Oyl","Poppy Pappy"],
     "A bald, vein-patterned cultist kneels eating a live gull. Popeye drives its face into the cobbles. Pappy, drifting, names it: the hunger comes first, before the rite — they can't stop eating when He's close. And He's close now. He's been close a year.",
     ['"The hunger comes first. Before the rite."','"He\'s here now."']),
    (48, A2, "The Leaning Walls", "EXT. WAREHOUSE BLOCK - NIGHT", "60",
     "The Service Alley", ["Popeye","Olive Oyl","Poppy Pappy"],
     "The warehouse walls lean in toward each other until the sky at the roofline is a hand-wide strip. Olive: don't look at it, look at the ground — the walls aren't leaning, the town is. They're walking into a fold. Pappy's loop and Olive's words start to mean the same thing.",
     ['"The walls aren\'t leaning. The town is leaning. We are walking into a fold."']),
    (49, A2, "The Fold", "EXT. WAREHOUSE ALLEY - DEEPER - NIGHT", "61",
     "The Service Alley", ["Popeye","Olive Oyl","Poppy Pappy","Swee'Pea"],
     "The alley has bent since they last looked — the way back is impossibly to their left, behind the wall they just walked. Walk straight, Olive says; don't look for the turn, the turn is the door. A beat too late, the warehouse doors open on both sides.",
     ['"Walk straight. Don\'t look for the turn. The turn is the door."']),
    (50, A2, "The Ambush", "EXT. WAREHOUSE ALLEY - AMBUSH - NIGHT", "62",
     "The Service Alley", ["Popeye","Olive Oyl","Poppy Pappy","Swee'Pea"],
     "Six cultists, three a side, in an alley too narrow for more than single file. Olive hands the boy to Pappy and tells him to run. She kills one with a boarding-house kitchen knife; Popeye snaps a neck to reach her. Pappy carries Swee'Pea off down the alley. Popeye and Olive fight the last two back to back, both bleeding by the end.",
     ['(Olive) "Run."','"Stay on me." / "Stay on me back."']),
    (51, A2, "Wimpy's Death", "EXT. ASYLUM - ROOFLINE BASE - NIGHT", "64",
     "Innsbrook Asylum", ["J. Wellington Wimpy","The Sleeper"],
     "Cultists ring Wimpy on the roof, patient, not yet touching him. He looks past them to the harbor and sees the dome rising — the size of the harbor, moving toward Innsbrook. His face registers not horror but recognition, and a terrible relief at being right. His heart goes before they can. The bell swings once more, quiet, and the cultists turn and walk down toward the church.",
     ['"Hah."','"Tuesday."']),
    (52, A2, "Pappy and the Boy", "EXT. WAREHOUSE ALLEY - FURTHER DOWN - NIGHT", "65",
     "The Service Alley", ["Poppy Pappy","Swee'Pea","Eugene"],
     "Pappy carries the silent boy through the bending alley, eyes down, talking himself through a tangled lineage as the leaf fails. The boy puts a small hand on his cheek and Pappy steadies.",
     ['"...yeah, all right."']),
    (53, A2, "The Plaza, Three Cultists", "EXT. ALLEY - END - NIGHT", "65",
     "The Plaza", ["Poppy Pappy","Swee'Pea","The Lead Cultist"],
     "The leaning walls open onto the plaza fifty feet from the green-lit church doors. Pappy sets the boy down and three waiting cultists step out of the shadow. The lead one demands the boy. Pappy puts Swee'Pea behind his legs and goes for a rusted gaff hook left against the wall.",
     ['"Don\'t gotta win. Just gotta hold."']),
    (54, A2, "Pappy's Fight", "EXT. ALLEY MOUTH - PAPPY'S FIGHT - NIGHT", "67",
     "The Plaza", ["Poppy Pappy","Swee'Pea","Eugene","The Lead Cultist"],
     "Seventy-something and half-mad, but a brawler since 1875. Pappy guts the first with the gaff, drops the second with a headbutt and the iron flat. The lead cultist lifts him one-handed — the hood falls back on a jaw unhinged in two places — and Pappy, seeing Eugene now sitting calm beside the boy, drives a folding knife up under the jaw. They both fall; the cultist goes still.",
     ['(Lead Cultist) "The blood. The blood is enough."']),
    (55, A2, 'Made It Three', "EXT. ALLEY MOUTH - AFTER - NIGHT", "68",
     "The Plaza", ["Poppy Pappy","Swee'Pea","Eugene"],
     "Pappy on his back, three dead around him, can't get up and knows it. The boy kneels with a hand on his chest; Eugene crosses and sets a wrong-jointed paw beside it. Pappy gives his last words and the light goes. A fourth, large shadow falls across all three.",
     ['"Tell my boy I made it three."']),
    (56, A2, "Bluto Takes the Boy", "EXT. ALLEY MOUTH - BLUTO - NIGHT", "70",
     "The Plaza", ["Bluto Brutus","Swee'Pea","Eugene","Poppy Pappy"],
     "Bluto has crossed the plaza on foot, unhurried, not smiling. He and Eugene regard each other — two adjacent powers ignoring each other entirely — and he holds out a patient open hand to the boy. Swee'Pea takes his hand off Pappy's chest, stands, and puts it in Bluto's. No resistance, no fear: recognition, not capture. Bluto walks him toward the church.", []),
    (57, A2, "Eugene at the Threshold", "EXT. ALLEY MOUTH - AFTER - NIGHT", "70",
     "The Plaza", ["Eugene","Poppy Pappy"],
     "Eugene's paw lingers on Pappy's chest, then lifts. The yellow thing crosses to the church threshold and sits, watching the doors. Whether it could have stopped what just happened has no answer. END OF ACT TWO.", []),
    (58, A3, "Over the Bodies", "EXT. WAREHOUSE ALLEY - DEEPER - NIGHT", "71",
     "The Service Alley", ["Popeye","Olive Oyl"],
     "Bloody and breathing hard over the last two cultists, Popeye's hand pressed to the barrel-hook wound in his side. One word each — 'Pap,' 'The boy' — and they run.", []),
    (59, A3, "Running the Fold", "EXT. WAREHOUSE ALLEY - RUNNING - NIGHT", "71",
     "The Service Alley", ["Popeye","Olive Oyl"],
     "The alley keeps bending; they keep their eyes on their feet. Olive, who knows the way, reaches the mouth first.", []),
    (60, A3, "Pappy in the Plaza", "EXT. ALLEY MOUTH - PLAZA - NIGHT", "71",
     "The Plaza", ["Popeye","Olive Oyl","Poppy Pappy","Eugene"],
     "Olive sees the church, then the dead, then Pappy, and runs to him. Popeye walks the last twenty feet, kneels, lays a hand on his father's chest, and closes the open eyes sailor-fashion. Olive confirms the count — three of them. The boy is in the church, on the altar; they've done sorry already. They cross past Eugene at the threshold, and Popeye tells it: you should have done something. Eugene gives no answer. They go in.",
     ['"Three of them, Popeye." / "Yeah. He did."','"We did sorry already." / "We did."','"Y\'shoulda done somethin\'."']),
    (61, A3, "Inside the Church", "INT. CHURCH OF INNSBROOK - NAVE - NIGHT", "74",
     "The Church of Innsbrook", ["Popeye","Olive Oyl","Bluto Brutus","Swee'Pea","The Sleeper"],
     "Inside is bigger than outside, the ceiling a dark moving underside, the altar wet-black on dry floor. A hundred cultists kneel and sway; Swee'Pea lies on the altar by his own posture; Bluto stands behind it with a curved knife. He spots Popeye down the long nave and is genuinely glad — he'd rather use the man than the boy. 'Step away from the boy.' Popeye chews one of his last two leaves and changes.",
     ['"Sailor! You came."','"The boy is the substitute. I\'d much rather use you."','"Now."']),
    (62, A3, "Down the Center Aisle", "INT. CHURCH - NAVE - POPEYE'S FIGHT - NIGHT", "77",
     "The Church of Innsbrook", ["Popeye","Olive Oyl"],
     "Popeye goes down the aisle like a man through brush — breaking jaws, using a falling body as a hammer, vaulting pews to put down an orderly-type that turns for Olive. She moves up in his wake toward the altar.",
     ['"Move, Olive." / "Moving."']),
    (63, A3, "Olive Reaches the Altar", "INT. CHURCH - ALTAR - NIGHT", "77",
     "The Church of Innsbrook", ["Olive Oyl","Swee'Pea","Bluto Brutus"],
     "Olive lifts the calm, unscreaming boy off the altar; he turns his face into her shoulder. Bluto doesn't stop her — he picks up the curved knife instead and walks down the aisle toward Popeye, past her without a look.", []),
    (64, A3, "Popeye and Bluto", "INT. CHURCH - CENTRAL AISLE - NIGHT", "78",
     "The Church of Innsbrook", ["Popeye","Bluto Brutus"],
     "The cultists clear a circle. Bluto remembers the recipe — Pappy chewed it once on the Margaret Anne and threw three of his brothers over — and tries the cruelest lie: the thing in the cell was never your father, just Innsbrook wearing his face. A flicker of doubt, then gone: Popeye knew his pap by the wrist, the warning, the choosing. Bluto needs him mostly alive and is allowed to take a great deal off him. 'Try.'",
     ['"He was my pap when he held my wrist."','"The rite needs you alive. Mostly alive." / "Try."']),
    (65, A3, "The Pew", "INT. CHURCH - POPEYE VS. BLUTO - NIGHT", "79",
     "The Church of Innsbrook", ["Popeye","Bluto Brutus"],
     "Bluto, fed thirty years, is faster and stronger — knife across the sleeve, pommel to the head, boot grinding Popeye's leaf-dense hand. He gloats that the recipe doesn't last and the three minutes are nearly up, and he's right; the density is thinning. He lets Popeye stand so it'll 'look right when they tell it later.' Popeye breaks the knife wrist, gets lifted by the throat, and drives a splintered pew up under the jaw into whatever is above. Bluto smiles with wood through his head and topples.",
     ['"...your three minutes are nearly up."','"All right, ya got me down. Once. Won\'t be twice."','"You\'re too late, sailor. He\'s already waking."']),
    (66, A3, "The Not-Ceiling Opens", "INT. CHURCH - NAVE - NIGHT - CONTINUOUS", "82",
     "The Church of Innsbrook", ["Popeye","Olive Oyl","Swee'Pea","The Sleeper"],
     "The surviving cultists aren't looking at Popeye or Bluto — they're looking up, at the dark space resolving into the underside of a vast opening eyelid. Popeye gets Olive and the boy out the doors while the cultists pray.",
     ['"Olive! Run!"']),
    (67, A3, "Out the Church Doors", "EXT. CHURCH OF INNSBROOK - DOORS - NIGHT", "83",
     "The Church of Innsbrook", ["Popeye","Olive Oyl","Swee'Pea"],
     "The harbor at the head of the pier is boiling and steaming green; the far end, where the Hesperus sits, is still calm. The boat, now.",
     ['"The boat. Now." / "Pappy —" / "Later."']),
    (68, A3, "Past Pappy", "EXT. SERVICE ALLEY - CRAB-POTS - NIGHT - BRIEF", "83",
     "The Plaza", ["Popeye","Poppy Pappy","Olive Oyl"],
     "Passing the alley mouth Popeye sees his father's body, the three dead, the gaff in the wall, the knife still in his hand. He stops for exactly one second.",
     ['"Three of \'em, Pap. Yeah."']),
    (69, A3, "The Long Pier", "EXT. LONG PIER - NIGHT", "83",
     "The Long Pier", ["Popeye","Olive Oyl","Swee'Pea"],
     "They run the pier, the water too calm on either side, the chant behind them turning from triumph to plea.", []),
    (70, A3, "The Hesperus", "EXT. LONG PIER - END - NIGHT", "84",
     "The Hesperus", ["Popeye","Olive Oyl","Swee'Pea"],
     "Popeye slings them aboard the schooner, casts off, and hauls. The sails fill with a wind that isn't blowing. He puts Olive on the wheel, pointed at the harbor mouth, and the Hesperus moves.",
     ['"Mainsail. Foresail. Now. Olive — the wheel."']),
    (71, A3, "Pulling Away", "EXT. INNSBROOK HARBOR - NIGHT - WIDE", "85",
     "Innsbrook Harbor", ["Popeye","Olive Oyl"],
     "The schooner pulls away. On the wharf the whole town — men and women — pours out of the church and kneels, weeping with hands raised toward the harbor, worshipping in the open for the first time. The water churns in stages: pier, then mid-harbor, then ahead of the boat.", []),
    (72, A3, "Cthulhu Rises", "EXT. HARBOR - NIGHT - CTHULHU RISES", "85",
     "Innsbrook Harbor", ["Popeye","Olive Oyl","The Sleeper"],
     "It rises in fragments — a shoreline-sized limb to port, a different one to starboard (not a matched pair), then a dome the size of a small building with eyes set wrong, in a number the camera won't let you count, full of the church's green light. Steer, Popeye says. Where? Toward Him.",
     ['"Steer." / "Where." / "Toward Him."']),
    (73, A3, "The Last of the Leaf", "EXT. HESPERUS - BOW - NIGHT", "86",
     "The Hesperus", ["Popeye","Olive Oyl","Swee'Pea"],
     "At the bow Popeye opens the tin: the last piece, a thumbnail, the whole of his grandmother's leaf. He looks at it, at the rising thing, at Olive and the boy. 'All right, Nana.' He chews.",
     ['"All right, Nana."']),
    (74, A3, "The Second Change", "EXT. HESPERUS - DECK - POPEYE'S SECOND CHANGE - NIGHT", "87",
     "The Hesperus", ["Popeye","Olive Oyl","Swee'Pea"],
     "Not a man with a tool this time but a tool with a man inside it — coat splitting, six inches bigger and far denser, eyes that don't blink. He tells Olive to tie the wheel on Him and get below with the boy and not come up. She says he'll die; probably, he agrees. He tells the boy to take care of his ma. They settle the apology one last time and she goes below.",
     ['"Tie the wheel. Hold her at Him. Then get below ... And don\'t come up."','"Probably." / "Yeah, all right. Probably."']),
    (75, A3, 'The Wrong Town Tonight', "EXT. HESPERUS - BOW - NIGHT - CONTINUOUS", "88",
     "The Hesperus", ["Popeye","The Sleeper"],
     "Alone, full sail, wind from Him. The forty-foot dome is fully up, the thing in the eyes seeing him specifically, the limbs reaching for the schooner. Popeye sets a hand on the bowsprit and refuses, even now, to get the name right.",
     ['"Cathula. Cathulu. Whatever yer name is. Yer in the wrong town tonight."']),
    (76, A3, "The Ramming", "EXT. HESPERUS - RAMMING - NIGHT", "89",
     "The Hesperus", ["Popeye","The Sleeper"],
     "The schooner hits Him at the chest; the bowsprit drives in; the strained mainmast snaps, falls forward like a lance, and impales the dome from above. The scream is a sound a geometry makes when geometry is wounded. Every window in Innsbrook bursts; Boston feels a note in the bedrock. The thing withdraws faster than it rose, and every kneeling cultist on the wharf falls face-down as one.", []),
    (77, A3, "The Wreck", "EXT. HESPERUS - WRECK - NIGHT - CONTINUOUS", "89",
     "The Hesperus", ["Popeye","Olive Oyl","Swee'Pea"],
     "Bowsprit gone, forward third stove in, mainmast snapped — but afloat. The wind that filled the sails went out with the thing. The tide takes her, slow, out the harbor mouth, past the wharf and the face-down robes and the church, out to open water.", []),
    (78, A3, "Against the Mast", "EXT. HESPERUS - DECK - NIGHT", "90",
     "The Hesperus", ["Popeye"],
     "Popeye sits against the broken mast stub, shrunk back to a man, bleeding from wounds we didn't see him take, the leaf gone and nothing left. He turns his head to the cabin door and calls Olive up.",
     ['"Olive. Come up."']),
    (79, A3, "The Cabin Doorway", "EXT. HESPERUS - CABIN DOORWAY - NIGHT", "90",
     "The Hesperus", ["Popeye","Olive Oyl","Swee'Pea"],
     "Olive comes up with the boy, kneels, takes his hand. They're out; He's not dead, only hurt, real hurt; not coming back tonight. She starts to tell him about Pappy and he stops her — he saw, he knows. Bluto didn't have to take the boy. He took him anyway.",
     ['"You\'re alive." / "Maybe." / "Don\'t joke." / "Wasn\'t joking."','"He took him anyway." / "Yeah. He did."']),
    (80, A3, "Dawn (Swee'Pea's Eyes)", "EXT. HESPERUS - DECK - DAWN", "91",
     "The Hesperus", ["Popeye","Olive Oyl","Swee'Pea","Eugene"],
     "Olive asleep on his shoulder, Popeye watching the sun like he isn't sure it'll come. Swee'Pea sits a few feet off, watching him, having never spoken. The first real light catches the boy's eyes wrong — a faint green wet, the same light that was in the church doors, in Bluto, in the rising thing. Faint enough to doubt; bright enough not to. The boy smiles like a man recognizing an old friend. Popeye's face does not change. On the broken bowsprit, Eugene tilts its head late toward Popeye, holds the look, then turns back to the horizon. Three souls aboard. Maybe four. THE END.",
     ['"Y\'all right, boy?" (no answer)']),
]

acts_count = {A1:0, A2:0, A3:0}
for s in scenes:
    acts_count[s[1]] += 1
assert len(scenes) == 80, f"expected 80 scenes, got {len(scenes)}"

act_folder = {A1:"Act One", A2:"Act Two", A3:"Act Three"}
act_tag = {A1:"#act-one", A2:"#act-two", A3:"#act-three"}

for num, act, title, slug, page, place, chars, synopsis, lines in scenes:
    sid = f"S{num:02d}"
    note_name = f"{sid} - {title}"
    front = {"type":"scene","scene":sid,"act":act,"page":f"p.{page}","slug":slug,
             "location":place,"characters":chars,"tags":["#scene", act_tag[act][1:]]}
    body = f"# {sid} — {title}\n\n> {slug}  ·  p.{page}\n\n"
    body += "## Synopsis\n\n" + synopsis + "\n\n"
    if lines:
        body += "## Key lines\n\n" + "\n".join(f"- {ln}" for ln in lines) + "\n\n"
    body += "## In this scene\n\n"
    body += "**Place:** [[" + place + "]]\n\n"
    body += "**Characters:** " + ", ".join(f"[[{c}]]" for c in chars) + "\n\n"
    prev_link = f"[[S{num-1:02d} - {scenes[num-2][2]}]]" if num > 1 else "—"
    nxt_link = f"[[S{num+1:02d} - {scenes[num][2]}]]" if num < len(scenes) else "—"
    body += f"## Navigation\n\nPrev: {prev_link}  ·  Next: {nxt_link}\n\n"
    body += f"{act_tag[act]} #scene"
    write(f"Scenes/{act_folder[act]}/{note_name}.md", fm(front) + body)

# ===========================================================================
# THEMES
# ===========================================================================
themes = [
    ("Find Somebody, Don't Fight It Alone", {"type":"theme","tags":["#theme","#spine"]},
     """# Find Somebody, Don't Fight It Alone

The film's spine. [[Grandma Popeye|Nana]]'s deathbed instruction: her people beat
the thing on [[The Aegean]] not with a weapon but together — *they had each other,
that was most of it* — and her warning is that [[Poppy Pappy|Pappy]] ran alone and
it never stopped calling. See [[They Had Each Other]].

Paid off without ever being quoted again: [[Olive Oyl]] is what saves [[Popeye]];
Popeye is what saves Olive. The one they can't save together — [[Swee'Pea]] — is
what they carry.

## Touch points

[[S06 - Nana's Deathbed]] · [[S44 - The Cellar Confession (II)]] · [[S79 - The Cabin Doorway]] · [[S80 - Dawn (Swee'Pea's Eyes)]]

#theme #spine
"""),
    ("They Had Each Other", {"type":"theme","tags":["#theme","#spine"]},
     """# They Had Each Other

[[Grandma Popeye|Nana]]'s answer to *how'd they win* — *"They had each other. That
was most of it."* The quietest line in the script and its thesis: the only defense
against [[The Sleeper]] is not being alone with it. Drives every relationship beat
between [[Popeye]] and [[Olive Oyl]]. Connected to
[[Find Somebody, Don't Fight It Alone]].

#theme #spine
"""),
    ("We Did Sorry Already", {"type":"theme","tags":["#theme"]},
     """# We Did Sorry Already

[[Popeye]]'s refusal to keep relitigating [[Olive Oyl]]'s betrayal. First as *be
mad at ya later* in the cellar, then crystallized into the recurring *"we did sorry
already"* — at the church plaza and again, last, on the deck when she apologizes
before he faces the thing. Grace as a decision, not a feeling.

## Touch points

[[S44 - The Cellar Confession (II)]] · [[S60 - Pappy in the Plaza]] · [[S74 - The Second Change]]

#theme
"""),
    ("Don't Look Back", {"type":"theme","tags":["#theme"]},
     """# Don't Look Back

[[J. Wellington Wimpy|Wimpy]]'s repeated instruction — *the kindest thing you can do
for me is to not look back* — and the thing [[Popeye]] tells himself in the brush on
[[Bluff Road]]. An Orphic note: survival depends on not turning to witness the
sacrifice behind you. Popeye looks, once, each time anyway.

## Touch points

[[S29 - The Bell (Wimpy's Plan)]] · [[S37 - The Moon, and Wimpy]] · [[S40 - The River of Robes]]

#theme
"""),
    ("Naming Is Calling", {"type":"theme","tags":["#theme","#cosmology"]},
     """# Naming Is Calling

[[Grandma Popeye|Nana]]'s rule: *the kind of thing ya don't ask the name of —
namin' a thing like that's the same as callin' it.* The cult never names
[[The Sleeper]]. The film never does either. Popeye's last act of defiance at the
bow is to deliberately get the name **wrong** — *"Cathula. Cathulu. Whatever yer
name is."* Refusing to name it right is refusing to call it.

## Touch points

[[S06 - Nana's Deathbed]] · [[S75 - The Wrong Town Tonight]]

#theme #cosmology
"""),
    ("The Cult Is the Town", {"type":"theme","tags":["#theme"]},
     """# The Cult Is the Town

The horror isn't a sect hidden in a healthy town — the cult **is** the town, men and
women, old and young, whole. The script deliberately puts women across every
level: the [[Woman on the Stoop]], the [[The Waitress|waitress]] with her pity, the
[[Cell Six Woman]] holding her own mind, the procession, the congregation, the
kneelers on the wharf. Complicity is communal and total; the few who resist do it
silently and alone (see [[Complicity]]).

## Touch points

[[S05 - Up Main Street]] · [[S15 - The Procession]] · [[S61 - Inside the Church]] · [[S71 - Pulling Away]]

#theme
"""),
    ("Complicity", {"type":"theme","tags":["#theme"]},
     """# Complicity

The moral engine. [[Olive Oyl]] took the deal, fed the boy, and didn't warn
[[Popeye]]. [[Castor]] helps but knows his reason is also the hook. The
[[The Waitress|waitress]] pities but stays silent. The whole town worships to
survive. The film withholds easy judgment: everyone's reason is good, and the reason
is the hook. Tied to [[The Cult Is the Town]] and [[We Did Sorry Already]].

## Touch points

[[S24 - Castor in the Alley]] · [[S42 - The Cellar Confession (I)]] · [[S44 - The Cellar Confession (II)]]

#theme
"""),
    ("The Smile", {"type":"theme","tags":["#theme","#visual-contract"]},
     """# The Smile

The visual contract, stated on the first pages and closed on the last. A small,
private smile — *like a man recognizing an old friend* — on [[Bluto Brutus|Young
Bluto]]'s face over the side of the [[The Margaret Anne]] in 1912; the same phrase,
exactly, on [[Swee'Pea]]'s face at dawn. The smile is the mark of [[The Sleeper]]'s
claim. Bluto dies smiling because he believes he won.

## Touch points

[[S01 - The Margaret Anne, 1912]] · [[S65 - The Pew]] · [[S80 - Dawn (Swee'Pea's Eyes)]]

#theme #visual-contract
"""),
    ("The Boots", {"type":"theme","tags":["#theme","#visual-contract","#motif"]},
     """# The Boots

The motif that carries the film's central rule without a word of explanation: the
taken **take their boots off** and leave them squared in a row before they walk into
the sea. It runs in three beats —

- **Plant** — the row of boots along the rail of the [[The Margaret Anne]], the
  [[The Captain|captain]] adding his, in [[S01 - The Margaret Anne, 1912]].
- **Pay** — the [[The Wharf Warehouse|warehouse of boots]], hundreds of pairs tied
  at the laces, in [[S25 - The Warehouse of Boots]]. [[Popeye]] reads it as a *count*
  and never learns of what.
- **Detonate** — [[Roy Oyl]] **barefoot** on [[The Long Pier]] in
  [[S43 - Roy on the Pier]], stepping off with no splash.

The audience learns the rule in the first minutes; Popeye never does. The in-world
mechanic is [[How the Sleeper Takes]]. [[Bluto Brutus]]'s *"Let me help ya with yer
boots"* is the cult's hospitality and his whole job in one line.

## Touch points

[[S01 - The Margaret Anne, 1912]] · [[S25 - The Warehouse of Boots]] · [[S43 - Roy on the Pier]]

#theme #visual-contract #motif
"""),
    ("The Green Light", {"type":"theme","tags":["#theme","#visual-contract"]},
     """# The Green Light (motif)

The visual sign of possession: a faint greenish wet *behind* the eyes, not in front
of them. In [[George]]'s eyes in the cell, in [[Bluto Brutus]], spilling from the
church doors, in [[The Sleeper]]'s eyes as it rises, and finally — faint enough to
doubt, bright enough not to — in [[Swee'Pea]]'s eyes at dawn. The through-line that
makes the ending land. For the in-world mechanic see the Lore note
[[The Green Light (lore)]].

## Touch points

[[S33 - The Lower Corridor]] · [[S72 - Cthulhu Rises]] · [[S80 - Dawn (Swee'Pea's Eyes)]]

#theme #visual-contract
"""),
    ("The Angle Is the Door", {"type":"theme","tags":["#theme","#geometry"]},
     """# The Angle Is the Door

Wrong geometry as the entity's signature and its means of entry. The leaning town,
the [[The Fold|fold]] in the warehouse alley, [[Innsbrook Asylum|Cell Five]] whose
far corner is farther than the cell is deep, the [[The Not-Ceiling|not-ceiling]] of
the church. [[Poppy Pappy|Pappy]]'s broken loop — *in the angle, son, the angle is
the door* — and [[Olive Oyl]]'s *the turn is the door* turn out to be literal. Space
is the threshold. See [[The Fold]].

## Touch points

[[S34 - Pappy's Cell]] · [[S48 - The Leaning Walls]] · [[S49 - The Fold]] · [[S66 - The Not-Ceiling Opens]]

#theme #geometry
"""),
    ("The Spiral", {"type":"theme","tags":["#theme","#motif"]},
     """# The Spiral

A figure whose loops don't behave the way a spiral should — the eye keeps trying to
follow it inward and getting pushed out. Drawn by [[Swee'Pea]] on the floorboards and
by the [[Cell Two Woman]] on her wall in fingernail, hundreds layered, the newest
wet. A shared symptom linking the vessel and the broken; a small instance of
[[The Angle Is the Door|wrong geometry]].

## Touch points

[[S18 - The Spiral]] · [[S33 - The Lower Corridor]]

#theme #motif
"""),
    ("Tuesday", {"type":"theme","tags":["#theme","#motif"]},
     """# Tuesday

The cartoon gag played straight. [[J. Wellington Wimpy|Wimpy]]'s hamburger *payable
Tuesday* is a running joke that becomes his epitaph — his last word on the asylum
roof, as his heart gives out, is *"Tuesday."* The film's method in miniature: the
cartoon names and bits are never winked at; the dread does the work.

## Touch points

[[S11 - Wimpy and the Hamburger]] · [[S51 - Wimpy's Death]]

#theme #motif
"""),
    ("The Watchers", {"type":"theme","tags":["#theme","#motif"]},
     """# The Watchers

Being seen as a constant low dread: curtains that move and faces that vanish when
looked at directly, [[Swee'Pea]]'s unblinking cat-attention, the town that is *not
deserted, watched.* Inverted at the very end — the watcher is the boy, and [[Popeye]]
is the one who sees and does not let his face change. [[Eugene]] is the purest
watcher: present at every horror, intervening in none.

## Touch points

[[S12 - Dusk on the Square]] · [[S18 - The Spiral]] · [[S80 - Dawn (Swee'Pea's Eyes)]]

#theme #motif
"""),
]
for name, frontmatter, body in themes:
    write(f"Themes/{name}.md", fm(frontmatter) + body)

# ===========================================================================
# LORE
# ===========================================================================
lore = [
    ("The Tin", {"type":"lore","tags":["#lore","#object"]},
     """# The Tin

A small, round, battered, tarnished tin, soft from a hundred years of handling.
[[Grandma Popeye|Nana]]'s, passed mother to child down [[The Bloodline]]. Holds
[[The Leaf]]. The rule: *you eat it when ya can't no more*, and *you don't tell
nobody what's in it.* [[Poppy Pappy|Pappy]] credits it with keeping him from being
usable when he broke. [[Popeye]] carries it in his shirt pocket and touches it like
a talisman throughout.

## Related

- [[The Leaf]] · [[The Bloodline]] · [[Grandma Popeye]] · [[Popeye]]

#lore #object
"""),
    ("The Leaf", {"type":"lore","tags":["#lore","#object"]},
     """# The Leaf

A single coiled green leaf in [[The Tin]], damp-looking though the tin is dry. *What
saved our family before.* The script never calls it spinach and Popeye never explains
it (see [[Spinach Is Never Named]]).

Chewed, it makes a man briefly more than a man — denser, clearer, his hands like
struck wood. It lasts only three to five minutes, then *goes through a man.* Used in
pinches: on [[Poppy Pappy|Pappy]] for lucidity, twice; on [[Popeye]] in the church;
and the last thumbnail at the bow, where the change is different in kind — *a tool
with a man inside it.*

## Related

- [[The Tin]] · [[The Bloodline]] · [[Popeye]]

#lore #object
"""),
    ("Spinach Is Never Named", {"type":"lore","tags":["#lore","#craft"]},
     """# Spinach Is Never Named

Craft rule, not in-world fact. [[The Leaf]] is never called spinach and its power is
never explained — same discipline as the straight-faced cartoon names and
[[Tuesday]]. Naming or explaining it would tip the film toward the wink it refuses.
Compare the cult never naming [[The Sleeper]] ([[Naming Is Calling]]).

#lore #craft
"""),
    ("The Bloodline", {"type":"lore","tags":["#lore","#cosmology"]},
     """# The Bloodline

[[Grandma Popeye|Nana]]'s line, traced back to a place on [[The Aegean]] where the
family fought one of these things and won, and *the ones who won got marked.* The
marking passes to sons and is *what makes the rite take* — which is why the cult
needs a specific man, not just any blood. [[Poppy Pappy|Pappy]] is of the line but
broken and unusable; [[Popeye]] is the only one left who isn't, making him the
primary vessel. [[Swee'Pea]] is the bred backup.

## Related

- [[The Aegean]] · [[The Rite]] · [[Popeye]] · [[Poppy Pappy]]

#lore #cosmology
"""),
    ("The Aegean", {"type":"lore","tags":["#lore","#cosmology","#offscreen"]},
     """# The Aegean

Offscreen, deep past. The place by the sea where [[The Bloodline|Nana's people]]
first fought a thing that should not be fought and *won the only kind of winning you
can have against it* — turned away, not killed — and got marked for it. The origin of
[[The Tin]], [[The Leaf]], and the rule *they had each other, that was most of it*
([[They Had Each Other]]). Never shown; the script's one deliberate window onto a
much older war.

#lore #cosmology #offscreen
"""),
    ("How the Sleeper Takes", {"type":"lore","tags":["#lore","#cosmology"]},
     """# How the Sleeper Takes

The central rule of the film's cosmology, taught in the first minutes and never
stated aloud: [[The Sleeper]] does not seize bodies. It **calls**, and the called
go **willingly**. The taken take their boots off first, square them in a row, and
walk into the sea without a splash — calm, unhurried, answering an old friend.

This is why the whole cult apparatus exists: the rite, the bait letter, the bred
vessel, the twenty-year patience. He cannot simply grab a marked man; the man must
be brought to the point of going. It is dramatized three times, in escalating
intimacy:

- The [[The Captain|captain]] of the [[The Margaret Anne]] demonstrates it cold —
  boots at the rail, off the stern, no splash ([[S01 - The Margaret Anne, 1912]]).
- [[Poppy Pappy|Young Pappy]] feels it reaching *into his own hands* at the laces,
  and the only escape is to refuse the water entirely — he leaves by
  [[S02 - The Whaleboat|whaleboat]], not by going in.
- [[Roy Oyl]] answers it years later, barefoot, off [[The Long Pier]]
  ([[S43 - Roy on the Pier]]).

The visible counter-evidence is the boot-count: see [[The Boots]] and
[[The Wharf Warehouse]]. The taken cannot be unshod against their will — which is
why the boots are *removed,* not *taken,* and why there are so many.

## Related

- [[The Boots]] · [[The Sleeper (lore)]] · [[The Captain]] · [[Roy Oyl]] · [[The Rite]]

#lore #cosmology
"""),
    ("The Boots", {"type":"lore","tags":["#lore","#object","#motif"]},
     """# The Boots (object)

The physical sign of [[How the Sleeper Takes|the taking]]. Those who answer the call
remove their boots and leave them behind, squared and tied, before walking into the
sea. The cult collects and keeps them — bins of hundreds in [[The Wharf Warehouse]],
a count of everyone the town has given over across decades. The motif's
craft/structure side is [[The Boots]] under Themes; here it is the in-world artifact.

- Row at the rail of the [[The Margaret Anne]], 1912; the [[The Captain|captain]]
  adds his.
- The warehouse hoard, dusted at the back, fresh at the front.
- [[Roy Oyl]] leaves his on [[The Long Pier]] (he is barefoot when he steps off).

## Related

- [[How the Sleeper Takes]] · [[The Wharf Warehouse]] · [[The Captain]] · [[The Margaret Anne]]

#lore #object #motif
"""),
    ("The Sleeper (lore)", {"type":"lore","tags":["#lore","#cosmology"]},
     """# The Sleeper (cosmology)

In-world notes on the entity; the character note is [[The Sleeper]]. The cult's
cosmology: a vast thing in the deep that *remembers* the [[The Bloodline|marked
line]] every couple of generations and *sends something* to call its descendants
home. It does not take bodies — it calls, and the called walk in willingly (see
[[How the Sleeper Takes]]). It claims people young (it called [[Roy Oyl]] and
[[Bluto Brutus|Bluto]] from boyhood), its proximity warps space ([[The Fold]]) and
drives the cult to [[Hunger Before the Rite|feed]]. It cannot be killed, only wounded
and *turned away.* Naming it correctly calls it ([[Naming Is Calling]]).

## Related

- [[How the Sleeper Takes]] · [[The Rite]] · [[The Green Light (lore)]] · [[The Bloodline]] · [[Naming Is Calling]]

#lore #cosmology
"""),
    ("The Rite", {"type":"lore","tags":["#lore","#cosmology"]},
     """# The Rite

The cult's working. It needs a **vessel** of [[The Bloodline]]: a *primary* (a marked
man — [[Popeye]]) and a bred *backup* (the boy — [[Swee'Pea]]), used only if the
primary isn't taken. The vessel must be *whole* — you can't use a broken one, which
spares [[Poppy Pappy|Pappy]]. Performed in [[The Church of Innsbrook]] over the vessel
on the wet-black altar, the whole town in the pews, [[Bluto Brutus]] officiating with
a curved knife, under the opening [[The Not-Ceiling|not-ceiling]]. It has windows tied
to the tide; [[The Sleeper]] half-risen mid-rite is the moment Popeye exploits.

## Related

- [[The Vessel System]] · [[How the Sleeper Takes]] · [[The Sleeper (lore)]] · [[Bluto Brutus]] · [[The Church of Innsbrook]]

#lore #cosmology
"""),
    ("The Vessel System", {"type":"lore","tags":["#lore","#cosmology"]},
     """# The Vessel System

How the backup is made. When [[The Bloodline|the line of vessels]] runs thin the cult
**breeds** one a generation: the mother is chosen, the father *not chosen* (sometimes
a man, sometimes something else); she gives the boy over and walks into the harbor;
the boy is placed with an **outside household** — a non-cult family — to be *raised
among the living so he tastes like the living when they take him.* [[Olive Oyl]] is
that outside household for [[Swee'Pea]]; her own life is the price of raising him and
giving him over willingly. See [[Complicity]].

## Related

- [[The Rite]] · [[Olive Oyl]] · [[Swee'Pea]] · [[Roy Oyl]]

#lore #cosmology
"""),
    ("The Covenant", {"type":"lore","tags":["#lore","#mechanic"]},
     """# The Covenant (and the Bell)

The cult's binding obligations. Chief plot mechanic: when [[The Bell]] on the
[[Innsbrook Asylum]] roof rings — breach, escape, incursion — *every able-bodied
cultist in town is required to run for the asylum.* It empties the wharf, the
boarding houses, the harbormaster's office, and the church for ten or twelve minutes.
[[J. Wellington Wimpy|Wimpy]] has watched it happen twice and uses it as the escape
window. See [[The Bell]].

## Related

- [[The Bell]] · [[The Cult Is the Town]] · [[J. Wellington Wimpy]]

#lore #mechanic
"""),
    ("The Bell", {"type":"lore","tags":["#lore","#object","#mechanic"]},
     """# The Bell

A big brass ship's bell on an iron frame at the corner of the [[Innsbrook Asylum]]
roof, with a pull-rope down the granite wall to a ground-level cleat. Rung on any
breach. Under [[The Covenant]] it compels every cultist to run uphill, emptying the
town for ten to twelve minutes — the window the rescue depends on.
[[J. Wellington Wimpy|Wimpy]] rings it himself and dies beside it.

## Related

- [[The Covenant]] · [[Innsbrook Asylum]] · [[J. Wellington Wimpy]]

#lore #object #mechanic
"""),
    ("The Asylum's Purpose", {"type":"lore","tags":["#lore","#cosmology"]},
     """# The Asylum's Purpose

[[Innsbrook Asylum]] is not for care. *"The kind of place they put people in when
they stop being people."* It is where the cult holds those exposed to [[The Sleeper]]
and breaks them — sorting the usable from the unusable. The cells show the spectrum:
the standing man, the spiral-drawer, [[George]] with his eyes already taken, the
[[Cell Six Woman]] still holding her mind, and [[Poppy Pappy|Pappy]], too broken to be
a vessel. *Nobody who goes in there is sane. That's the point.*

## Related

- [[Innsbrook Asylum]] · [[The Broken]] · [[The Rite]]

#lore #cosmology
"""),
    ("The Fold", {"type":"lore","tags":["#lore","#cosmology","#geometry"]},
     """# The Fold

Where [[The Sleeper]]'s proximity bends space. The town leans; the warehouse alley's
walls draw together until the sky is a hand-wide strip; the alley *bends since you
last looked at it* so the way back is impossibly to one side; the turn itself becomes
a threshold. *The walls aren't leaning. The town is leaning. We are walking into a
fold.* Foreshadowed by [[Innsbrook Asylum|Cell Five]] (corner farther than the cell is
deep) and named by [[Poppy Pappy|Pappy]]'s loop, *the angle is the door* (see
[[The Angle Is the Door]]).

## Related

- [[The Service Alley]] · [[The Angle Is the Door]] · [[The Not-Ceiling]] · [[The Sleeper (lore)]]

#lore #cosmology #geometry
"""),
    ("The Not-Ceiling", {"type":"lore","tags":["#lore","#cosmology","#geometry"]},
     """# The Not-Ceiling

Inside [[The Church of Innsbrook]] is bigger than outside, and the ceiling is not a
ceiling — a dark space full of slow movement, *the underside of a vast surface seen
from below the waterline.* During [[The Rite]] it resolves into texture, an opening
eyelid, the entity coming through the [[The Fold|fold]] from above rather than out of
the harbor. The church is a second door.

## Related

- [[The Church of Innsbrook]] · [[The Fold]] · [[The Rite]] · [[The Sleeper (lore)]]

#lore #cosmology #geometry
"""),
    ("The Green Light (lore)", {"type":"lore","tags":["#lore","#cosmology"]},
     """# The Green Light (mechanic)

In-world, the green wet *behind* the eyes is the visible sign that [[The Sleeper]] has
taken or is taking someone — the cult's mark. It is consistent across scale: one
[[George|inmate]]'s eyes, [[Bluto Brutus|Bluto]]'s, the light spilling from the church
doors, the entity's own eyes, and [[Swee'Pea]]'s at dawn. Eyes that are *still theirs*
([[Cell Six Woman]]) are the counter-sign of a mind not yet taken. The motif's
craft/structure side is [[The Green Light]] under Themes.

## Related

- [[The Sleeper (lore)]] · [[Swee'Pea]] · [[The Rite]]

#lore #cosmology
"""),
    ("Hunger Before the Rite", {"type":"lore","tags":["#lore","#cosmology"]},
     """# Hunger Before the Rite

A symptom of [[The Sleeper]]'s nearness: the cult *can't stop themselves eating* when
He's close. Seen in the cultist devouring a live gull in the [[The Service Alley|service
alley]]. [[Poppy Pappy|Pappy]] names the order — *the hunger comes first, before the
rite* — and reads it as proof the entity is already present.

## Related

- [[The Service Alley]] · [[Poppy Pappy]] · [[The Rite]]

#lore #cosmology
"""),
    ("The Wrong Cross", {"type":"lore","tags":["#lore","#object"]},
     """# The Wrong Cross

The cross on [[The Church of Innsbrook]] steeple: two beams crossed at a wrong angle,
with a third short, almost vestigial beam where no Christian cross has ever had one.
The first hard sign, on Popeye's walk up [[Main Street]], that the town's faith has
been replaced. He touches [[The Tin]] without taking it out.

## Related

- [[The Church of Innsbrook]] · [[Main Street]] · [[The Tin]]

#lore #object
"""),
    ("What Is Eugene", {"type":"lore","tags":["#lore","#enigma"]},
     """# What Is Eugene

Open by design. [[Eugene]] is not explained, not aligned, and never acts — only
watches, from the wardrobe to the bowsprit. It says one word (*"Jeep"*); it sits with
[[Poppy Pappy|Pappy]] as he dies; it and [[Bluto Brutus]] ignore each other like two
adjacent powers. Whether it could have stopped the boy being taken, whether it is the
family's, the entity's, or neither — the script refuses to answer. Treat it as a
deliberate irreducible, not a gap to fill.

## Related

- [[Eugene]] · [[Swee'Pea]] · [[The Sleeper (lore)]] · [[Continuity & Open Questions]]

#lore #enigma
"""),
    ("The Broken", {"type":"lore","tags":["#lore"]},
     """# The Broken

The inmates of [[Innsbrook Asylum]] — those exposed to [[The Sleeper]] and not (yet)
made into vessels: [[Cell One Man]], [[Cell Two Woman]], [[George]], the empty
Cell Three with its smear, the off-screen occupant of the wrong-shaped Cell Five, the
[[Cell Six Woman]], and [[Poppy Pappy|Pappy]]. A spectrum from gone to holding. See
[[The Asylum's Purpose]].

## Related

- [[Innsbrook Asylum]] · [[The Asylum's Purpose]] · [[Poppy Pappy]]

#lore
"""),
    ("Continuity & Open Questions", {"type":"lore","status":"unresolved","tags":["#lore","#continuity"]},
     """# Continuity & Open Questions

Internal inconsistencies in the script itself, logged unresolved. The screenplay is
source of truth; these are for the writer to reconcile, not for the vault to fix.

## Timeline

- **Nineteen vs thirteen years.** In [[S42 - The Cellar Confession (I)]] Olive says
  she has not been able to leave *"in nineteen years."* The [[S43 - Roy on the Pier]]
  flashback is captioned *"Thirteen years ago"* (= 1919, which matches the synopsis's
  date for [[Roy Oyl]]'s death). Nineteen years would put it at 1913. The two figures
  don't reconcile.
- **The boy's arrival vs Bluto's promise.** On the pier [[Bluto Brutus]] promises a
  boy *"in four years, maybe five"* (so ~1923-24). But [[Swee'Pea]] is established as
  arriving *"four years ago"* (~1928) at age six. That leaves roughly a nine-year gap
  where the promise implies four to five.
- **Wimpy's "twelve years."** [[J. Wellington Wimpy|Wimpy]] cites twelve years of not
  leaving / not ringing the bell. Not necessarily in conflict, but it floats free of
  the 1919 / 1913 anchors above; worth pinning to a fixed date.

## Deliberate, not errors

- **Bluto's "your father is already dead" taunt** in [[S64 - Popeye and Bluto]] —
  *"the thing in that cell was Innsbrook wearing your father's face"* — contradicts
  the fact that [[Poppy Pappy|Pappy]] then fights and dies as himself. Read as
  psychological warfare; Popeye rejects it (*"He was my pap when he held my wrist"*).
- **[[Eugene]]'s nature** is intentionally unanswered. See [[What Is Eugene]].

## Notes

- The script's act breaks (Act One ends ~p.26, Act Two ends ~p.69) differ from the beat
  sheet's. This vault follows the script.
- Master scene count is 80 (POV/INSERT shots folded into parent scenes). Pass 7 added
  the prologue whaleboat beat and the warehouse-of-boots scene and renumbered
  accordingly.

#lore #continuity
"""),
]
for name, frontmatter, body in lore:
    write(f"Lore/{name}.md", fm(frontmatter) + body)

# ===========================================================================
# MOCs (generated from the data above)
# ===========================================================================
def moc_block(items):
    return "\n".join(f"- [[{n}]]" for n in items)

# Characters MOC grouped by role
char_by_role = {"lead": [], "antagonist": [], "supporting": [], "minor": [], "enigma": [], "cosmic": []}
for name, f, _ in characters:
    char_by_role.setdefault(f.get("role", "minor"), []).append(name)
write("_MOCs/Characters MOC.md", fm({"type":"moc","tags":["#moc"]}) + f"""# Characters MOC

The {sum(len(v) for v in char_by_role.values())} characters of *Popeye vs. Cthulhu*.

## Leads

{moc_block(char_by_role.get("lead", []))}

## Antagonists

{moc_block(char_by_role.get("antagonist", []) + char_by_role.get("cosmic", []))}

## Supporting

{moc_block(char_by_role.get("supporting", []))}

## The enigma

{moc_block(char_by_role.get("enigma", []))}

## Minor & the asylum

{moc_block(char_by_role.get("minor", []))}

## See also

- [[Places MOC]] · [[Scenes MOC]] · [[Themes MOC]] · [[Lore MOC]]

#moc
""")

write("_MOCs/Places MOC.md", fm({"type":"moc","tags":["#moc"]}) + f"""# Places MOC

Every location in the script, hub note first.

{moc_block([p[0] for p in places])}

## See also

- [[Characters MOC]] · [[Scenes MOC]] · [[Themes MOC]] · [[Lore MOC]]

#moc
""")

# Scenes MOC grouped by act
scene_lines = {A1: [], A2: [], A3: []}
for num, act, title, *_ in scenes:
    scene_lines[act].append(f"- [[S{num:02d} - {title}]]")
write("_MOCs/Scenes MOC.md", fm({"type":"moc","tags":["#moc"]}) + f"""# Scenes MOC

80 master scenes, organized by the script's act breaks. POV/INSERT shots are folded
into their parent scene. See [[Continuity & Open Questions]] on the count and the
act-break decision.

## Act One — Innsbrook (pp.1-27) · {len(scene_lines[A1])} scenes

{chr(10).join(scene_lines[A1])}

## Act Two — The Asylum & the Fold (pp.28-70) · {len(scene_lines[A2])} scenes

{chr(10).join(scene_lines[A2])}

## Act Three — The Harbor (pp.71-94) · {len(scene_lines[A3])} scenes

{chr(10).join(scene_lines[A3])}

## See also

- [[Characters MOC]] · [[Places MOC]] · [[Themes MOC]] · [[Lore MOC]]

#moc
""")

write("_MOCs/Themes MOC.md", fm({"type":"moc","tags":["#moc"]}) + f"""# Themes MOC

Motifs, recurring lines, and the visual contract.

## The spine

- [[Find Somebody, Don't Fight It Alone]]
- [[They Had Each Other]]

## Recurring lines & beats

- [[We Did Sorry Already]]
- [[Don't Look Back]]
- [[Tuesday]]

## The visual contract

- [[The Smile]]
- [[The Boots]]
- [[The Green Light]]
- [[The Spiral]]
- [[The Angle Is the Door]]

## Atmosphere & cosmology

- [[Naming Is Calling]]
- [[The Cult Is the Town]]
- [[Complicity]]
- [[The Watchers]]

## See also

- [[Characters MOC]] · [[Places MOC]] · [[Scenes MOC]] · [[Lore MOC]]

#moc
""")

write("_MOCs/Lore MOC.md", fm({"type":"moc","tags":["#moc"]}) + f"""# Lore MOC

Worldbuilding atoms — the cosmology, the objects, the mechanics.

## The inheritance

- [[The Tin]]
- [[The Leaf]]
- [[Spinach Is Never Named]]
- [[The Bloodline]]
- [[The Aegean]]

## The entity & the rite

- [[The Sleeper (lore)]]
- [[How the Sleeper Takes]]
- [[The Rite]]
- [[The Vessel System]]
- [[The Green Light (lore)]]
- [[Hunger Before the Rite]]
- [[Naming Is Calling]]

## The boots

- [[The Boots]]

## Geometry

- [[The Fold]]
- [[The Not-Ceiling]]
- [[The Angle Is the Door]]

## Places & mechanics

- [[The Covenant]]
- [[The Bell]]
- [[The Asylum's Purpose]]
- [[The Broken]]
- [[The Wrong Cross]]

## Enigma & continuity

- [[What Is Eugene]]
- [[Continuity & Open Questions]]

## See also

- [[Characters MOC]] · [[Places MOC]] · [[Scenes MOC]] · [[Themes MOC]]

#moc
""")

# ===========================================================================
# REPORT + ZIP
# ===========================================================================
counts = {}
for root, dirs, files in os.walk(VAULT):
    md = [f for f in files if f.endswith(".md")]
    if md:
        rel = os.path.relpath(root, VAULT)
        counts[rel] = len(md)
total = sum(counts.values())

print("Vault built. Note counts by folder:")
for k in sorted(counts):
    print(f"  {k}: {counts[k]}")
print(f"  TOTAL: {total} notes")
print("Scene counts:", acts_count)

zip_path = os.path.join(OUT_ROOT, "PopeyeVault.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(VAULT):
        for f in files:
            fp = os.path.join(root, f)
            arc = os.path.relpath(fp, os.path.dirname(VAULT))
            z.write(fp, arc)
print(f"Zipped -> {zip_path}")
