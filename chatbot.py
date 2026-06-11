# =========================================================
# Gemini Terminal Chatbot
# A simple command-line chatbot powered by Google's Gemini API.
# =========================================================

# 'os' lets us read environment variables (used to safely store our API key)
import os

# This is Google's official Python library for using Gemini models
import google.generativeai as genai


def main():
    # -----------------------------------------------------
    # STEP 1: Set up the API key
    # -----------------------------------------------------
    # We get the API key from an environment variable called GEMINI_API_KEY.
    # NEVER write your real API key directly in the code -
    # that is unsafe, especially if you push this to GitHub.
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        print("ERROR: No API key found.")
        print("Please set the GEMINI_API_KEY environment variable before running this script.")
        print("Example (Windows PowerShell): $env:GEMINI_API_KEY='your_key_here'")
        print("Example (Mac/Linux): export GEMINI_API_KEY='your_key_here'")
        return

    # Tell the Gemini library to use our API key
    genai.configure(api_key=api_key)

    # -----------------------------------------------------
    # STEP 2: Choose the AI model
    # -----------------------------------------------------
    # "gemini-1.5-flash" is fast and free-tier friendly.
    model = genai.GenerativeModel("gemini-2.0-flash-lite")

    # -----------------------------------------------------
    # STEP 3: Start a chat session
    # -----------------------------------------------------
    # A "chat session" remembers previous messages,
    # so the AI can have a real conversation with context.
    chat = model.start_chat(history=[])

    print("=" * 50)
    print(" Gemini Terminal Chatbot")
    print(" Type your message and press Enter.")
    print(" Type 'exit' or 'quit' to stop.")
    print("=" * 50)

    # -----------------------------------------------------
    # STEP 4: Main conversation loop
    # -----------------------------------------------------
    while True:
        # Get input from the user
        user_input = input("\nYou: ")

        # Allow the user to exit the chatbot
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # Don't send empty messages to the API
        if user_input.strip() == "":
            continue

        try:
            # Send the user's message to Gemini and get a response
            response = chat.send_message(user_input)

            # Print the AI's reply
            print(f"\nGemini: {response.text}")

        except Exception as e:
            # If something goes wrong (e.g. network issue, invalid key),
            # show a friendly error instead of crashing.
            print(f"\n[Error] Something went wrong: {e}")


# This makes sure main() only runs when this file is executed directly,
# not when it's imported into another file.
if __name__ == "__main__":
    main()
