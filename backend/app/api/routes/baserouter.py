from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from backend.app.core.config import Settings,get_settings


baserouter = APIRouter()

@baserouter.get("/welcome")
async def welcome(settings: Settings = Depends(get_settings)):

    return JSONResponse(content={"message": "Welcome to the Health Agent API",
                                    "App_Info": {
                                        "Name": settings.APP_NAME,
                                     "Version": settings.APP_VERSION
                                }
                                                }
                        )