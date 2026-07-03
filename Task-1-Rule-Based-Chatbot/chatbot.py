from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

RESPONSES = {

    "greeting":
    "Hello 👋 I'm DecodeBot.\nType 'help' to explore my features.",

    "name":
    "I'm DecodeBot, a rule-based AI assistant built for DecodeLabs.",

    "status":
    "I'm functioning perfectly ⚡",

    "python":
    "Python is one of the most popular languages used in AI and Machine Learning.",

    "ai":
    "Artificial Intelligence enables machines to simulate human intelligence.",

    "project":
    "Project 1 focuses on deterministic decision-making using dictionaries.",

    "motivation":
    "Keep learning. Every expert was once a beginner 🚀",

    "fact":
    "AI was officially coined as a field in 1956.",

    "help":
    """
Commands Available

hello
hi
who are you
python
ai
motivate me
fact
date
time
project
bye
""",

    "bye":
    "Goodbye 👋 Keep building amazing things!"
}


INTENTS = {

    "hello":"greeting",
    "hi":"greeting",
    "hey":"greeting",

    "who are you":"name",
    "what is your name":"name",

    "how are you":"status",

    "python":"python",

    "what is python":"python",

    "ai":"ai",

    "what is ai":"ai",

    "project":"project",

    "tell me about project":"project",

    "motivate me":"motivation",

    "motivation":"motivation",

    "fact":"fact",

    "fun fact":"fact",

    "help":"help",

    "commands":"help",

    "time":"time",

    "date":"date",

    "today":"date",

    "bye":"bye",

    "exit":"bye",

    "quit":"bye"

}


def sanitize(text):

    return text.strip().lower()


def banner():

    print(Fore.CYAN)
    print("="*50)
    print("RULE BASED AI CHATBOT")
    print("DecodeLabs Internship Project")
    print("="*50)
    print(Style.RESET_ALL)


def response(user):

    intent = INTENTS.get(user)

    if intent is None:
        return "I don't understand that command. Type help."

    if intent == "time":
        return datetime.now().strftime(
            "Current Time : %I:%M:%S %p"
        )

    if intent == "date":
        return datetime.now().strftime(
            "Today's Date : %d %B %Y"
        )

    return RESPONSES[intent]


def statistics(messages):

    print()
    print("="*40)
    print("SESSION SUMMARY")
    print("="*40)
    print("Messages :",messages)
    print("="*40)


def main():

    banner()

    count = 0

    while True:

        user = input(
            Fore.YELLOW+"You : "
        )

        user = sanitize(user)

        if not user:

            continue

        count += 1

        reply = response(user)

        print(
            Fore.GREEN+
            "Bot : "+
            reply
        )

        print()

        if user in ["bye","exit","quit"]:

            break

    statistics(count)


if __name__ == "__main__":

    main()