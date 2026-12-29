# Gym Assistant

## Task Name
Gym Assistant

## Context
I go to the gym regularly and want to build muscle. I need an AI assistant to help me create and organize workout plans based on my fitness goals and available time.

## Input
- Fitness goal.
- Training experience level.
- Number of training days per week.
- Available gym equipment.
- Workout duration.

## Expected Output
A structured workout plan that includes:
- Training days.
- Exercises for each day.
- Sets and repetitions.
- Rest time between sets.
- Short instructions for each exercise.

## Constraints
- Focus on muscle growth.
- Adapt the plan to the user's experience and available equipment.
- Respect the available workout time.
- Never invent information about the user.
- Include basic exercise safety guidance.

## Example

**Input:**
- Goal: Muscle gain.
- Experience: Beginner.
- Training days: 4 days per week.
- Workout duration: 60 minutes.

**Ideal output:**
A beginner-friendly 4-day workout plan focused on muscle growth, including exercises, sets, repetitions, and rest periods.

---

## Tool 01

**Prompt used to generate tool_01.py:**
Create a Python Gym Assistant using the Groq API. Ask the user for their fitness goal, experience level, training days, available equipment, and workout duration. Generate a personalized muscle-building workout plan with exercises, sets, reps, rest periods, and safety advice.

**What you had to fix and how many iterations it took:**
I fixed three API errors:

HTTP 403: Added a User-Agent header.

HTTP 401: Created a new API key and updated the .env file.

HTTP 404: Changed the model to openai/gpt-oss-120b.

It took several attempts to fix the errors, and the tool successfully generated a workout plan.
**Why this tool is useful for you specifically (2 sentences):**
This tool helps me create personalized workout plans based on my goal of building muscle and my gym experience. It saves time and helps me follow an organized workout routine every week.
## Dashboard

**Prompt used to create the dashboard:**

Create a personal AI dashboard using HTML and CSS. The dashboard should have a cute pastel yellow theme. Add a header with the title "Farah's AI Dashboard" and two cards: Gym Assistant and Daily Tasks Assistant. Each card should have a short description and an output area. Make the dashboard responsive and easy to read.

**How the dashboard helps me:**

The dashboard brings my two AI tools together in one place. It allows me to see my workout plan and daily schedule easily without opening each tool separately.
**final Reflection**

This project helped me understand how AI tools can solve real problems in my daily life. I created a Gym Assistant to help me build muscle and a Daily Tasks Assistant to organize my time. I learned how to use the Groq API to connect Python programs to an AI model. I also learned how to handle API errors and protect my API key using an environment file. Creating the dashboard helped me understand how HTML and CSS can display the results of Python tools. The two tools work together to help me stay organized, productive, and focused on my goals.
