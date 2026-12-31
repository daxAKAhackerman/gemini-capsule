import logging

from gemini_serpens import SerpensServer

from gemini_capsule.endpoints.chat.chat import router as chat_router
from gemini_capsule.endpoints.gemlog import router as gemlog_router
from gemini_capsule.endpoints.root import router as root_router
from gemini_capsule.endpoints.settings.settings import router as settings_router
from gemini_capsule.tasks import task_registry

serpens_server = SerpensServer(ip="0.0.0.0", log_level=logging.DEBUG)

serpens_server.mount(router=root_router)
serpens_server.mount(router=gemlog_router, path="gemlog")
serpens_server.mount(router=chat_router, path="chat")
serpens_server.mount(router=settings_router, path="settings")

serpens_server.register_tasks(task_registry)

serpens_server.run()
