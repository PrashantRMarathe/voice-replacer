"""The Loose Screw: a 2-minute film lesson to copy (docs/FILM_LESSON_GUIDE.md). Invented story.

This file holds only words. Scenes: src/lessons/st/part1.tsx. Every clip is one line of voice.
Longer lessons also list their facts here with the source of each one, and the numbers of the
invented story, so the pages can never disagree."""
import re
import sys
import lesson_lib

ID = "st"
NAME = "film_starter"

INTRO_SCRIPT = (
    "One screw. It's smaller than your fingernail, and it holds a chair together. In Mina's café, it has been "
    "loose for nine days. Three people noticed. Nobody said a word. In this short film, you'll see how a small "
    "problem grows. And you'll learn how to stop one today.")
OUTRO_SCRIPT = (
    "Remember the screw. Small problems speak quietly, so listen early. See it, say it, and fix the cause. "
    "Here's your action for today. Find one thing that wobbles, and tell someone before you go home.")


def P(key, title, points, example, example_cue, scene, script):
    return {"key": key, "num": int(key[1:]), "title": title, "points": points, "example": example, "example_cue": example_cue, "scene": scene, "script": script}


PAGES = [
    # points = (text on the screen, words in the script where it appears). `scene` = what the picture shows.
    P("p01", "The Chair That Wobbled",
      [("A guest feels it, says nothing", "He changes seats"), ("A waiter hides the chair", "He pushes the chair"), ("Day 9: the leg gives way", "On day nine")],
      "The chair warned everyone for nine days.", "The chair had been warning",
      "A café. One chair rocks a little; a waiter slides it into the corner; on day nine its leg gives way.",
      "Part one. The warning. It starts with a wobble. A guest sits down, and the chair moves a little. He changes seats and "
      "says nothing. The next day, a waiter feels it too. He pushes the chair into the corner and gets back to work. "
      "On day nine, the leg gives way. A guest lands on the floor, shaken but not hurt. Was it bad luck? No. "
      "The chair had been warning everyone for nine days. What is wobbling where you work?"),
    P("p02", "Three Small Steps",
      [("See it", "See it"), ("Say it", "Say it"), ("Fix the cause", "Fix the cause")],
      "Rubber feet: 40 rupees a chair", "Rubber feet cost",
      "Three cards light up one by one; below, a chair gets a red tag, then rubber feet on an uneven floor.",
      "So Mina changes one thing. She doesn't blame anyone. She gives the team three small steps. See it. Say it. "
      "Fix the cause. Now a loose chair gets a red tag, and it leaves the room at once. Then Mina asks why the screws "
      "come loose. The floor is uneven, so every chair rocks all day. Rubber feet cost her forty rupees a chair. "
      "The wobble never comes back. Which step is missing in your team?"),
]
QUIZZES = [
    {"key": "quiz1", "num": 1, "after": "p02", "question": "You notice a small wobble in a chair. What's the best first move?",
     "options": ["Choose another chair", "Tag it and tell the team", "Put it in the corner", "Wait until it breaks"], "correct": 1,
     "explanation": "A problem nobody hears about can only grow.",
     "q_script": "Quick check. You notice a small wobble in a chair. What's the best first move?",
     "a_script": "Tag it, and tell the team. A problem nobody hears about can only grow."},
]
# How a word is spoken, when it differs from how it is written: (pattern, spoken form)
_SAY = []


def say(text):
    for pat, rep in _SAY: text = re.sub(pat, rep, text)
    return text


if __name__ == "__main__":
    lesson_lib.main(sys.modules[__name__])
