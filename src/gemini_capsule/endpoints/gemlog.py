from datetime import datetime

from gemini_serpens import Router
from gemini_serpens.gemsub import Gemsub, GemsubEntry
from gemini_serpens.response import SuccessResponse

from gemini_capsule.utils import ENGLISH_GEMINI_MIMETYPE

gemlog_router = Router()


@gemlog_router.add("")
def gemsub():
    entries = [
        GemsubEntry(
            title="Creating a Testing Tor Network From Scratch",
            link="gemlog/2024_10_05_creating_a_testing_tor_network_from_scratch.gmi",
            updated=datetime.strptime("2024-10-05", "%Y-%m-%d"),
        ),
        GemsubEntry(
            title="Using Tor Unlisted Exit Relays",
            link="gemlog/2024_10_12_using_tor_unlisted_exit_relays.gmi",
            updated=datetime.strptime("2024-10-12", "%Y-%m-%d"),
        ),
        GemsubEntry(
            title="Hacking Tor Exit Policies",
            link="gemlog/2024_10_19_hacking_tor_exit_policies.gmi",
            updated=datetime.strptime("2024-10-19", "%Y-%m-%d"),
        ),
        GemsubEntry(
            title="Privilege Escalation Using the Tor Control Protocol",
            link="gemlog/2024_10_26_privilege_escalation_using_the_tor_control_protocol.gmi",
            updated=datetime.strptime("2024-10-26", "%Y-%m-%d"),
        ),
        GemsubEntry(
            title="The Trials and Tribulations of Running a Tor Relay",
            link="gemlog/2026_10_27_the_trials_and_tribulations_of_running_a_tor_relay.gmi",
            updated=datetime.strptime("2026-10-27", "%Y-%m-%d"),
        ),
        GemsubEntry(
            title="A Look Back on HFCTF 2026 and Where Are We Headed",
            link="gemlog/2026_11_16_a_look_back_on_hfctf_2026_and_where_are_we_headed.gmi",
            updated=datetime.strptime("2026-11-16", "%Y-%m-%d"),
        ),
        GemsubEntry(
            title="Taking Over Renamed GitHub Account Repositories",
            link="gemlog/2021_05_17_taking_over_renamed_github_account_repositories.gmi",
            updated=datetime.strptime("2021-05-17", "%Y-%m-%d"),
        ),
    ]

    return SuccessResponse(
        body=Gemsub(
            title="Dax's Little Corner of the Internet",
            subtitle="I am a developer that appreciates human-written code. On Geminispace, I am the creator of Serpens.",
            entries=entries,
        ),
        mimetype=ENGLISH_GEMINI_MIMETYPE,
    )


gemlog_router.add_static("", "src/gemini_capsule/static/gemlog")
