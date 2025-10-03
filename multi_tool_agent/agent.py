import datetime
from zoneinfo import ZoneInfo
from google.adk.agents import Agent
# AIzaSyAxmrJNyI7VhlFV0N88m9WwNNGfTXdjHEg (API key)
# def get_weather(city: str) -> dict:
#     """Retrieves the current weather report for a specified city.

#     Args:
#         city (str): The name of the city for which to retrieve the weather report.

#     Returns:
#         dict: status and result or error msg.
#     """
#     if city.lower() == "new york":
#         return {
#             "status": "success",
#             "report": (
#                 "The weather in New York is sunny with a temperature of 25 degrees"
#                 " Celsius (77 degrees Fahrenheit)."
#             ),
#         }
#     else:
#         return {
#             "status": "error",
#             "error_message": f"Weather information for '{city}' is not available.",
#         }


# def get_current_time(city: str) -> dict:
#     """Returns the current time in a specified city.

#     Args:
#         city (str): The name of the city for which to retrieve the current time.

#     Returns:
#         dict: status and result or error msg.
#     """

#     if city.lower() == "new york":
#         tz_identifier = "America/New_York"
#     else:
#         return {
#             "status": "error",
#             "error_message": (
#                 f"Sorry, I don't have timezone information for {city}."
#             ),
#         }

#     tz = ZoneInfo(tz_identifier)
#     now = datetime.datetime.now(tz)
#     report = (
#         f'The current time in {city} is {now.strftime("%Y-%m-%d %H:%M:%S %Z%z")}'
#     )
#     return {"status": "success", "report": report}


# root_agent = Agent(
#     name="weather_time_agent",
#     model="gemini-2.0-flash",
#     description=(
#         "Agent to answer questions about the time and weather in a city."
#     ),
#     instruction=(
#         "You are a helpful agent who can answer user questions about the time and weather in a city."
#     ),
#     tools=[get_weather, get_current_time],
# )
from google.adk import AdkApp
import os
import shutil
import json

class FileOrganizerAgent(AdkApp):
    def define(self):
        self.model = "gemini-1.5-turbo"
        self.tools = []

    def run(self, inputs):
        folder_path = inputs.get("folder_path", "")
        if not folder_path or not os.path.exists(folder_path):
            return {"response": "Folder does not exist!", "files_sorted": []}

        # Define rules
        rules = {
            "Documents": [".pdf", ".docx", ".txt"],
            "Images": [".jpg", ".jpeg", ".png", ".gif"],
            "Media": [".mp4", ".mp3", ".mov"],
            "Archives": [".zip", ".rar", ".tar", ".gz"]
        }

        files_sorted = []

        for filename in os.listdir(folder_path):
            full_path = os.path.join(folder_path, filename)
            if os.path.isfile(full_path):
                moved = False
                ext = os.path.splitext(filename)[1].lower()
                for folder, exts in rules.items():
                    if ext in exts:
                        target_folder = os.path.join(folder_path, folder)
                        os.makedirs(target_folder, exist_ok=True)
                        shutil.move(full_path, os.path.join(target_folder, filename))
                        files_sorted.append({"file": filename, "moved_to": folder})
                        moved = True
                        break
                if not moved:
                    misc_folder = os.path.join(folder_path, "Misc")
                    os.makedirs(misc_folder, exist_ok=True)
                    shutil.move(full_path, os.path.join(misc_folder, filename))
                    files_sorted.append({"file": filename, "moved_to": "Misc"})

        # Save log
        log_path = os.path.join(folder_path, "organizer_log.json")
        with open(log_path, "w") as f:
            json.dump(files_sorted, f, indent=2)

        return {"response": f"Sorted {len(files_sorted)} files.", "files_sorted": files_sorted}
