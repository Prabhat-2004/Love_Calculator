
import hashlib
import random
from django.shortcuts import render


LOVE_QUOTES = [
    "Love is not about how many days you have been together, but how much you love each other every day. ❤️",
    "You are my today and all of my tomorrows. 💕",
    "True love is not perfect, but it is always worth it. ❤️",
    "Every love story is beautiful, but ours is my favourite. 💖",
    "Love is when two hearts beat as one. 💓",
    "You make my world brighter just by being in it. 🌹",
    "Distance means so little when someone means so much. 💞",
    "The best thing to hold onto in life is each other. ❤️",
    "Together is a wonderful place to be. 💑",
    "In your smile, I find my happiness. 💗",
]


SPECIAL_PAIRS = [
    ("prabhat", "preeti"),
    ("sanjay", "lija"),
    ("arabinda", "kajal"),
]


def calculate_love(boy, girl):

    boy = boy.strip().lower()
    girl = girl.strip().lower()

    if (boy, girl) in SPECIAL_PAIRS:
        return 100

    names = boy + "|" + girl

    hash_value = hashlib.sha256(
        names.encode()
    ).hexdigest()

    percentage = int(hash_value[:8], 16) % 101

    return percentage


def home(request):

    result = None
    boy = ""
    girl = ""
    quote = ""

    if request.method == "POST":

        boy = request.POST.get("boy", "").strip()
        girl = request.POST.get("girl", "").strip()

        if boy and girl:

            result = calculate_love(boy, girl)

            previous = request.session.get("previous_quote")

            available = [
                q for q in LOVE_QUOTES
                if q != previous
            ]

            quote = random.choice(available)

            request.session["previous_quote"] = quote

    return render(request, "calculator/home.html", {
        "result": result,
        "boy": boy,
        "girl": girl,
        "quote": quote,
    })
