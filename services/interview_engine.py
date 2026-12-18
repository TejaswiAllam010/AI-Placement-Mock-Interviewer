import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Load environment variables
load_dotenv()

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def generate_ai_response(prompt):

    # Retry configuration
    max_retries = 3

    for attempt in range(max_retries):

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            return response.text

        except errors.ServerError as e:

            if attempt < max_retries - 1:

                wait_time = 5 * (attempt + 1)

                print(
                    f"Gemini server busy. Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:

                raise Exception(
                    "Gemini server is currently busy. "
                    "Please try again after a few minutes."
                ) from e