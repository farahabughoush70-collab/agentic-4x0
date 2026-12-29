
"""
tool_02.py
Daily Tasks Assistant
Agentic 4x0 - Make It Yours
"""

import os
import sys
import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"

TEMPERATURE = 0.5
MAX_TOKENS = 2000


# ============================================================
# Load .env
# ============================================================

def load_env():
    script_dir = os.path.dirname(os.path.abspath(__file__))

    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(os.path.dirname(script_dir), ".env"),
        os.path.join(os.path.dirname(script_dir), "ex01", ".env")
    ]

    for filepath in candidates:
        if os.path.exists(filepath):
            with open(filepath, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()

                    if not line or line.startswith("#"):
                        continue

                    if "=" in line:
                        key, value = line.split("=", 1)
                        os.environ[key.strip()] = value.strip()

            return


# ============================================================
# Get API Key
# ============================================================

def get_api_key():
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print("\n[ERROR] GROQ_API_KEY not found.")
        print("Check your ex01/.env file.")
        sys.exit(1)

    return key


# ============================================================
# Collect user input
# ============================================================

def get_user_input():

    print("===================================")
    print("       DAILY TASKS ASSISTANT")
    print("===================================")

    print("\nEnter your daily tasks.")
    print("Write one task per line.")
    print("Press Enter on an empty line when finished.\n")

    tasks = []

    while True:
        task = input("Task: ").strip()

        if not task:
            break

        tasks.append(task)

    if not tasks:
        print("\n[ERROR] You must enter at least one task.")
        sys.exit(1)

    print("\nEnter the deadlines for your tasks.")
    print("If a task has no deadline, write 'None'.\n")

    deadlines = []

    for task in tasks:
        deadline = input(f"Deadline for '{task}': ").strip()
        deadlines.append({
            "task": task,
            "deadline": deadline if deadline else "Not specified"
        })

    available_time = input(
        "\nHow many hours do you have available today? "
    ).strip()

    priorities = input(
        "\nWhich tasks are most important to you? "
    ).strip()

    return {
        "tasks": deadlines,
        "available_time": available_time,
        "priorities": priorities
    }


# ============================================================
# AI Prompt
# ============================================================

SYSTEM_PROMPT = """
You are a professional Daily Tasks Assistant.

Your job is to help users organize their daily tasks and manage their time.

Follow these rules:

1. Organize all tasks into a clear daily schedule.
2. Respect the user's available time.
3. Prioritize urgent and important tasks.
4. Consider the deadlines provided by the user.
5. Include realistic breaks between tasks.
6. Give each task a suggested time duration.
7. Never remove a task without explaining why.
8. Never invent deadlines or user information.
9. If the available time is insufficient, explain this clearly.
10. Use simple language and a clear checklist.

The final result must be practical and easy to follow.
"""


# ============================================================
# Call Groq API
# ============================================================

def call_ai(user_data, api_key):

    user_prompt = f"""
Organize my daily tasks into a realistic schedule.

My tasks and deadlines:
{json.dumps(user_data["tasks"], indent=2)}

Available time:
{user_data["available_time"]} hours.

My priorities:
{user_data["priorities"]}

Please create:
- A daily schedule with suggested times.
- Priority levels for each task.
- Realistic breaks.
- A checklist of all tasks.
- Advice if the available time is insufficient.

Do not invent deadlines or remove my tasks.
"""

    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT.strip()
            },
            {
                "role": "user",
                "content": user_prompt.strip()
            }
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        GROQ_URL,
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "DailyTasksAssistant/1.0"
        },
        method="POST"
    )

    print("\nGenerating your daily schedule...")
    print("Please wait...\n")

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["choices"][0]["message"]["content"]

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8")

        print(f"\n[ERROR] HTTP {error.code}")
        print("Details:", details)

        if error.code == 401:
            print("Your API key may be invalid.")
        elif error.code == 404:
            print("The model may not be available.")
        elif error.code == 429:
            print("You may have exceeded your API rate limit.")

        return None

    except urllib.error.URLError as error:
        print("\n[ERROR] Connection failed:", error.reason)
        return None

    except (KeyError, IndexError, json.JSONDecodeError) as error:
        print("\n[ERROR] Unexpected API response:", error)
        return None


# ============================================================
# Main
# ============================================================

def main():

    load_env()
    api_key = get_api_key()

    user_data = get_user_input()

    result = call_ai(user_data, api_key)

    if result:
        print("===================================")
        print("         YOUR DAILY PLAN")
        print("===================================\n")

        print(result)

        print("\n===================================")
        print("              END")
        print("===================================")


if __name__ == "__main__":
    main()

