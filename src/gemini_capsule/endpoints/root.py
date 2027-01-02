from gemini_serpens import Router
from gemini_serpens.gemtext import Gemtext, HeadingLevel
from gemini_serpens.request import Hostname
from gemini_serpens.response import SuccessResponse

from gemini_capsule.utils import ENGLISH_GEMINI_MIMETYPE

router = Router()


@router.add("")
def home(hostname: Hostname):
    gemtext = Gemtext()

    gemtext.add_heading(
        level=HeadingLevel.HEADING, text="dax's Retreat"
    ).add_pre_formatted_text(
        alt_text="viewport",
        text=r"""╭──────────────────────────────────────────────────────────────────────────────╮
│◆╭──────────────────────────────────────────────────────────────────────────╮◆│
│ │      *     X       ⠁___     ___        ⠁                        x        │ │
│ │     ⠦              /_◎_\   /◍__\      ˯                 *                │ │
│ │                           ___         ˆ         ♯                        │ │
│ │                          /__◉\                                           │ │
│ │                                                                          │ │
│ │                ▒▒▒▒▒▒▒                  \     *                          │ │
│◆│              ▒▒▒▒░░▒▒▒▒▒                 \                               │◆│
│ │     ⠁       ▒▒▒▒▒▒▒▒▒▒▒▒▒                 \\        ⠁                    │ │
│ │             ▒▒░▒▒▒▒▒▒░░▒▒                 \\\                   X        │ │
│ │             ▒▒▒▒▒▒▒▒▒▒▒▒▒                  \\\                           │ │
│ │              ▒▒▒░▒▒▒▒▒▒▒                    \\\     ░░░░░░░░░░░░░        │ │
│ │                ▒▒▒▒▒▒▒                       \\\░░░░▒▒▒▒▒▒▒▒▒▒▒▒▒░░░░░   │ │
│ │                                              ░\\\▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒░░ │ │
│ │                   ⠁                       ░░░▓▓\\\▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓░│ │
│ │                                          ░▓▓▓▓▓▓\\\▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│ │
│◆│      *⠫                                ░░▓▓▓▓▓▓▓▓\\\▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│◆│
│ │                                       ░▒▒▒▒▒▒▒▒▒▒▒\\\▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒│ │
│ │                                       ░▒▒▒▒▒▒▒▒▒▒▒▒\\\▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒│ │
│ │                            ♯   ⠩     ░▒▒▒▒▒▒▒▒▒▒▒▒▒▒\\\▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒│ │
│ │                                     ░░░░░░░░░░░░░░░░░\\\░░░░░░░░░░░░░░░░░│ │
│ │     ⠁       x                       ░░░░░░░░░░░░░░░░░░\\\░░░░░░░░░░░░░░░░│ │
│ │▁▂▂▂▃▃▃▃▄▄▄▄▄▅▅▅▅▅▅▆▆▆▆▆▆▆▇▇▇▇▇▇▇██████▇▇▇▇▇▇▇▇▆▆▆▆▆▆▆▅▅▅▅▅▅▄▄▄▄▄▃▃▃▃▂▂▂▁▁│ │
│◆╰──────────────────────────────────────────────────────────────────────────╯◆│
╰────────────────────────────────────────────────────────────────────[V]iewport╯""",
    ).add_text(
        text="Hey geminaut! I'm glad you found your way all the way out here. In this quiet outpost, I share with you the stuff I like, the stuff I build, and the stuff I learn. Have a look around, and enjoy your stay!"
    )

    if not hostname.name.endswith(".onion"):
        gemtext.add_link(
            url="gemini://gemini4iejnjpeyy7e5y5kxcfkwkvkrfsl6wizks2z7hw7kru4ahmxad.onion",
            label="🧅 This capsule is also available as a hidden service over Tor",
        )
    else:
        gemtext.add_link(
            url="gemini://gemini.hackerman.ca",
            label="🌐 This capsule is also available on the clearnet",
        )

    gemtext.add_heading(
        level=HeadingLevel.SUB_HEADING, text="🎮 Promenade - To entertain yourself"
    ).add_link(
        url=".", label="⌨️ spacetyper: a minimalistic typing game [UNDER CONSTRUCTION]"
    ).add_link(
        url=".",
        label="🎰 Dabo tables: where you can spend your latinum [UNDER CONSTRUCTION]",
    )

    gemtext.add_heading(
        level=HeadingLevel.SUB_HEADING, text="🧘 Lounge - To relax"
    ).add_link(
        url="chat", label="💬 Chat with other geminauts that are hanging out here"
    ).add_link(url="gemlog", label="📖 Read about a bunch of things (gemlog)")

    gemtext.add_heading(
        level=HeadingLevel.SUB_HEADING,
        text="🛠️ Engineering - Where Gemini software is built",
    ).add_link(
        url="https://github.com/daxAKAhackerman/gemini-serpens",
        label="🐍 Gemini Serpens - A Python framework to create dynamic Gemini applications, inspired by FastAPI",
    ).add_link(
        url="https://github.com/daxAKAhackerman/gemini-capsule",
        label="🛸 This very capsule!",
    )

    gemtext.add_heading(
        level=HeadingLevel.SUB_HEADING,
        text="🎖️ Captain's quarters - If you want to get to know the captain",
    ).add_link(url="whoami", label="👤 A little bit about me").add_link(
        url="https://github.com/daxAKAhackerman", label="🐱 My GitHub"
    ).add_link(
        url="https://medium.com/@dax_dev",
        label="📚 My Medium (which I plan to ditch for this capsule)",
    ).add_link(
        url="https://app.hackthebox.com/users/16371",
        label="🥷 My HackTheBox profile (inactive for the moment)",
    ).add_link(
        url="https://blog.technowiz4rds.com/",
        label="🧙 CTF writeups my team and I wrote back in the days",
    ).add_link(
        url="https://discordapp.com/users/444700850942902273",
        label="💬 If you want to chat, you can contact me on Discord @ dax3095",
    ).add_link(
        url="mailto:samueldegrace@proton.me",
        label="📧 Or by email @ samueldegrace AT proton DOT me",
    )

    gemtext.add_heading(
        level=HeadingLevel.SUB_HEADING,
        text="🛏️ Your cabin - Stuff related to your identity",
    ).add_link(url="settings", label="⚙️ Settings")

    gemtext.add_heading(
        level=HeadingLevel.SUB_HEADING, text="☄️ Transporter room - Capsules that I like"
    ).add_link(url="gemini://gemini.rahuljuliato.com").add_link(
        url="gemini://sh0.xyz"
    ).add_link(url="gemini://gemini.miarecki.eu").add_link(
        url="gemini://outpost.fairlygood.net"
    )

    gemtext.add_heading(
        level=HeadingLevel.SUB_SUBHEADING,
        text="To everything that might have been... to everything that might yet be.",
    )

    return SuccessResponse(body=gemtext, mimetype=ENGLISH_GEMINI_MIMETYPE)


router.add_static(
    route="whoami",
    path="src/gemini_capsule/static/whoami.gmi",
    mimetype=ENGLISH_GEMINI_MIMETYPE,
)
