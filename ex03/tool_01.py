
import os
import sys
import json
import html
import urllib.request
import urllib.error


API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"


def load_env():
    """Load API key from the .env file."""
    current_dir = os.path.dirname(os.path.abspath(__file__))

    possible_paths = [
        os.path.join(current_dir, ".env"),
        os.path.join(current_dir, "..", ".env"),
        os.path.join(current_dir, "..", "ex01", ".env"),
        os.path.join(current_dir, "..", "..", "ex01", ".env")
    ]

    for path in possible_paths:
        if os.path.exists(path):
            with open(path, "r") as file:
                for line in file:
                    line = line.strip()

                    if line.startswith("GROQ_API_KEY="):
                        key = line.split("=", 1)[1].strip()
                        os.environ["GROQ_API_KEY"] = key
                        return


def get_api_key():
    """Get the Groq API key."""
    load_env()
    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        print("[ERROR] GROQ_API_KEY not found.")
        print("Please check your ex01/.env file.")
        sys.exit(1)

    return api_key


def get_user_input():
    """Collect fitness information from the user."""
    print("===================================")
    print("          MUSCLE GROWTH")
    print("===================================")

    goal = input("What is your fitness goal? ")

    experience = input(
        "What is your experience level? "
        "(Beginner/Intermediate/Advanced): "
    )

    while True:
        try:
            days = int(input("How many days per week can you train? "))

            if 1 <= days <= 7:
                break

            print("Please enter a number between 1 and 7.")

        except ValueError:
            print("Please enter a valid number.")

    equipment = input("What equipment is available? ")
    duration = input("How many minutes per workout? ")

    return {
        "goal": goal,
        "experience": experience,
        "days": days,
        "equipment": equipment,
        "duration": duration
    }


SYSTEM_PROMPT = """
You are a professional Gym Assistant specializing in muscle growth.

Create personalized workout plans.

For every workout plan:
- Adapt the plan to the user's experience level.
- Respect the number of training days.
- Use only available equipment.
- Respect workout duration.
- Include exercises for each training day.
- Include sets and repetitions.
- Include rest time between sets.
- Explain each exercise briefly.
- Include warm-up and recovery advice.
- Give safe and realistic recommendations.

Do not invent information about the user.
Make the output clear and easy to follow.
"""


def call_ai(user_data, api_key):
    """Send the user's information to Groq."""

    user_prompt = f"""
Create a personalized muscle growth workout plan:

Fitness goal: {user_data['goal']}
Experience level: {user_data['experience']}
Training days per week: {user_data['days']}
Available equipment: {user_data['equipment']}
Workout duration: {user_data['duration']} minutes

Create a complete weekly workout plan.
"""

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 3000
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
            "User-Agent": "GymAssistant/1.0"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result["choices"][0]["message"]["content"]

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8")
        print(f"\n[ERROR] HTTP {error.code}")
        print("Details:", details)
        return None

    except urllib.error.URLError as error:
        print("\n[ERROR] Connection failed:", error.reason)
        return None

    except (KeyError, IndexError, json.JSONDecodeError) as error:
        print("\n[ERROR] Unexpected API response:", error)
        return None


def save_to_dashboard(workout_plan):
    """Save the workout plan inside the dashboard HTML."""

    dashboard_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "dashboard",
        "index.html"
    )

    if not os.path.exists(dashboard_path):
        print("\n[WARNING] Dashboard HTML file not found.")
        return

    with open(dashboard_path, "r", encoding="utf-8") as file:
        content = file.read()

    start_marker = "<!-- GYM_OUTPUT_START -->"
    end_marker = "<!-- GYM_OUTPUT_END -->"

    if start_marker not in content or end_marker not in content:
        print("\n[WARNING] Gym output markers not found in HTML.")
        return

    safe_plan = html.escape(workout_plan)

    output_html = (
        "\n<pre id=\"gym-output\">"
        + safe_plan
        + "</pre>\n"
    )

    start = content.index(start_marker) + len(start_marker)
    end = content.index(end_marker)

    content = content[:start] + output_html + content[end:]

    with open(dashboard_path, "w", encoding="utf-8") as file:
        file.write(content)

    print("\n[Dashboard] Workout plan saved successfully!")


def main():
    api_key = get_api_key()

    user_data = get_user_input()

    print("\nGenerating your workout plan...")
    print("Please wait...\n")

    workout_plan = call_ai(user_data, api_key)

    if workout_plan:
        print("\n===================================")
        print("       YOUR WORKOUT PLAN")
        print("===================================\n")

        print(workout_plan)

        save_to_dashboard(workout_plan)

        print("\n===================================")
        print("          END OF PLAN")
        print("===================================")


if __name__ == "__main__":
    main()

