import os

LETTER = (
    "Hey — I know how that feels. That sick, stomach-drop moment when the money "
    "is just gone, and the voice in your head starts calling you careless. I've "
    "been there. Hear this: one bad trade doesn't make you a fool. It makes you "
    "a beginner who paid tuition, like the rest of us did.\n\n"
    "Here's the one thing I'd keep: never put in money you can't afford to lose — "
    "not because you're scared, but because that's what keeps you calm enough to "
    "think straight next time. Write down what happened and what you'd do "
    "differently. That's the lesson; the rest is noise.\n\n"
    "You haven't lost your judgment, just some money. Breathe, learn it, and keep "
    "going. I'm here if you want to talk."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(LETTER)

if __name__ == "__main__":
    main()
