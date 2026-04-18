from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import requests
import os


class PushNotificationInput(BaseModel):
    """A message to be sent by tool to the user"""
    argument: str = Field(..., description="The message to be sent by tool to the user.")

class PushNotificationTool(BaseTool):
    name: str = "Send a push notification"
    description: str = (
        "This tool is used to send push notifications to the user"
    )
    args_schema: Type[BaseModel] = PushNotificationInput

    def _run(self, argument: str) -> str:
        response = requests.post(
            "https://api.pushover.net/1/messages.json",
            data={
                "token": os.getenv("PUSHOVER_TOKEN"),
                "user": os.getenv("PUSHOVER_USER"),
                "message": argument,
            }
        )
        if response.status_code == 200:
            return "Push notification sent successfully."
        return f"Failed to send push notification: {response.text}"

