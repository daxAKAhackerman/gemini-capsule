import logging

from gemini_serpens import SerpensServer

from gemini_capsule.endpoints.chat.chat import chat_router
from gemini_capsule.endpoints.gemlog import gemlog_router
from gemini_capsule.endpoints.root import root_router

serpens_server = SerpensServer(ip="0.0.0.0", log_level=logging.DEBUG)

serpens_server.mount(router=root_router)
serpens_server.mount(router=gemlog_router, path="gemlog")
serpens_server.mount(router=chat_router, path="chat")

serpens_server.run()
