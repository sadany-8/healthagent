from fastapi import FastAPI
from backend.app.api.routes.userfile import router
from backend.app.api.routes.baserouter import baserouter
from backend.app.api.routes.question import router as question_router

app = FastAPI()
app.include_router(question_router)



