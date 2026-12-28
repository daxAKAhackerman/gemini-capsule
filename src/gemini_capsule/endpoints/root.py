from gemini_serpens import Router

from gemini_capsule.utils import ENGLISH_GEMINI_MIMETYPE

root_router = Router()

root_router.add_static(
    route="",
    path="src/gemini_capsule/static/index.gmi",
    mimetype=ENGLISH_GEMINI_MIMETYPE,
)
root_router.add_static(
    route="whoami",
    path="src/gemini_capsule/static/whoami.gmi",
    mimetype=ENGLISH_GEMINI_MIMETYPE,
)
