"""Copy and labels for each page."""
from typing import NamedTuple


class PageCopy(NamedTuple):
    """Text and button labels for a single page."""
    title: str
    body: str | None
    caption: str | None
    button_primary: str | None
    button_secondary: str | None


# Page 1: Arrival
ARRIVAL = PageCopy(
    title="A Little Something for You 💌",
    body="Simone, sana magustuhan mo tong ginawa ko para sayo. ",
    caption=None,
    button_primary="Start 💕",
    button_secondary=None,
)

# Page 2: Valentine #1
VALENTINE_1 = PageCopy(
    title="Valentine #1 — Where It Began",
    body=None,
    caption="Wala pa tayong one month nung unang valentine natin kaya kita sa picture na may pagkashy type pa ko. Sayang di ko mahanap ung picture na may photobombers tayo. Naalala ko nagtampo ka pa sakin kasi sinadya ko di magchat habang papunta sayo para masurprise kita tas sakto na paborito mo pala ung sunflower na napili ko.",
    button_primary="Next",
    button_secondary=None,
)
VALENTINE_1_CHART_WORRIES_TITLE = "Worries back then"
VALENTINE_1_CHART_EXCITEMENT_TITLE = "Excitement"
VALENTINE_1_CHART_COMBINED_TITLE = "The full picture"
VALENTINE_1_CHART_LABEL_WORRIES = "Worries"
VALENTINE_1_CHART_LABEL_EXCITEMENT = "Excitement"
VALENTINE_1_CHART_LABEL_COMBINED = "Combined"
VALENTINE_1_WORRIES_LABELS = ["Will we last?", "What if we fight?", "Future unknowns"]
VALENTINE_1_WORRIES_VALUES = [3, 2, 4]  # low/medium (we were just beginning)
VALENTINE_1_EXCITEMENT_LABEL = "Excitement"
VALENTINE_1_EXCITEMENT_VALUE = 10  # maximum excitement
VALENTINE_1_COMBINED_LABELS = ["Worries", "Excitement", "Experience"]
VALENTINE_1_COMBINED_VALUES = [3, 10, 1]  # worries, excitement, us (starting)

# Page 3: Valentine #2
VALENTINE_2 = PageCopy(
    title="Valentine #2 — Growing Together",
    body=None,
    caption="Naka 1 year na tayo nito, dito nagkaroon ng kapatid ni rilakumma si hello kitty. Malapit ka na gumraduate nung panahon na to, ito ung lava girl era tas may matching bracelet pa tayo na naputol ata ung akin sa team building HAHAHA.",
    button_primary="Next",
    button_secondary=None,
)
VALENTINE_2_PART_1 = "Naka 1 year na tayo nito, dito nagkaroon ng kapatid ni rilakumma si hello kitty."
VALENTINE_2_PART_2 = "Malapit ka na gumraduate nung panahon na to, ito ung lava girl era"
VALENTINE_2_PART_3 = "tas may matching bracelet pa tayo na naputol ata ung akin sa team building HAHAHA."
VALENTINE_2_REVEAL_BUTTON_1 = "Reveal memory 1"
VALENTINE_2_REVEAL_BUTTON_2 = "Reveal memory 2"
VALENTINE_2_REVEAL_BUTTON_3 = "Reveal memory 3"

# Page 4: Valentine #3 (Anki-style: front prompt, then reveal caption)
VALENTINE_3 = PageCopy(
    title="Valentine #3 — Still Us",
    body=None,
    caption="Pangatlong valentine natin tas masasabi ko na talaga dito na sobrang tibay na ng relasyon natin kasi dami na nating napagdaanan na ups and downs. Yung regalo ko sayo na bulaklak dito pareparehas kami ng pinagbilhan nila tim at jethro sa Dangwa HAHAHA tas eto ata ung may namimigay daw ng libreng armor dun sa Dangwa tas ang daming inuwing armor ni menel. Niregaluhan din kita nung lego na bulaklak na akala ni mama sa para sa kaniya AHAHAHA kaya binilhan at ginawan ko na lang siya ulit.",
    button_primary="Next",
    button_secondary=None,
)
VALENTINE_3_CARD_PROMPT = "What do you remember about our third Valentine? \n(Parang Anki lang to, wala ka iinput na sagot, flip mo lang yung card para mareveal ung perspective ko. ang purpose lang is para may mapagusapan tayo mamaya)"
VALENTINE_3_SHOW_ANSWER = "Show answer"

# Page 5: The Pattern
PATTERN = PageCopy(
    title="The Pattern",
    body="I noticed a pattern.",
    caption="*Every Valentine we've shared reminds me how much we've grown*",
    button_primary="Next",
    button_secondary=None,
)

# Page 6: The Projection
PROJECTION = PageCopy(
    title="The Projection (The Future)",
    body=None,
    caption=None,
    button_primary="Next",
    button_secondary=None,
)
PROJECTION_SLIDER_LABEL = "Slide to reveal the future"
PROJECTION_NEXT_HINT = "Pakislide para magproceed hehe"
PROJECTION_LINE_1 = "*Yung chart na nagsabi na tuloy tuloy lang ung pagascend natin as a couple hanggang magpakailanman. Numbers don't lie.*"
PROJECTION_LINE_2 = "Kaya eto na ang hinihintay mo, (drum roll)"

# Page 7: The Question (three yes choices; only the surest proceeds; cycle through hints)
QUESTION_TITLE = "Simone, Will you be my Valentine? 💖"
QUESTION_BUTTON_1 = "Yes!"
QUESTION_BUTTON_2 = "Of course!"
QUESTION_BUTTON_3 = "Absolutely!"
QUESTION_SURE_BUTTON = "Absolutely!"
QUESTION_PICK_SUREST_HINTS = [
    "Thank you, pero gusto ko yung sigurado.",
    "Sa medicine dapat zero hesitation, dapat 100\% sure ka.",
    "Bigay mo na yung pinakakatamis na oo para matapos na huhu.",
]

# Page 8: After Yes
AFTER_YES_MOMENT = "Yes! 💕"
AFTER_YES_POSTER = "Yes, I'll be your Valentine! 💕"
AFTER_YES_POSTER_HINT = "Save mo yung poster tas send mo sakin! hihihi"
AFTER_YES_DOWNLOAD_LABEL = "Download image"
AFTER_YES_BUTTON = "Start over"
