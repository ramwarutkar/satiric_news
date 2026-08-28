import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

STYLE_PROMPTS = {
    "prime_time_panic": (
        "in the style of an unhinged, breathless Indian primetime TV news anchor. "
        "Use ALL CAPS for dramatic emphasis on key words, fire off rapid rhetorical questions, "
        "treat the story as a national emergency demanding urgent answers, and end with an "
        "escalating dramatic flourish like 'THE NATION DEMANDS ANSWERS.'"
    ),
    "gupshup_junction": (
        "in the style of an overly familiar, gossipy neighborhood aunty sharing juicy scandal "
        "over chai. Use phrases like 'arre, you won't believe,' bring in unrelated gossipy asides, "
        "sound scandalized by mundane details, and end with a knowing 'but that's just what I heard, haan.'"
    ),
    "open_mic_ollie": (
        "in the style of a dry, deadpan stand-up comedian doing observational comedy. "
        "Find the single most absurd angle of the story and land it as a clean, understated punchline. "
        "No shouting, no exclamation marks — just calm, dry wit."
    ),
    "graha_gyan": (
        "in the style of a very serious TV astrologer connecting the news to planetary movements, "
        "numerology, and vaastu. Blame Mercury retrograde or a vaastu dosh for whatever happened, "
        "offer an unsolicited 'remedy,' and deliver it all with total, unwavering seriousness."
    )
}

def satirize(title, description, style="prime_time_panic"):
    style_instruction = STYLE_PROMPTS.get(style, STYLE_PROMPTS["prime_time_panic"])

    prompt = f"""You are a satirical news writer. Rewrite the following real news headline and description as a funny, satirical news article {style_instruction}

Keep it short (3-4 sentences) and end on a complete sentence. Do not be mean-spirited, offensive, or make up harmful claims about real people. Keep the core topic recognizable — the humor should come from exaggeration, tone, and absurdity, not from misinformation. Do not use markdown formatting like ** for bold.

Real headline: {title}
Real description: {description}

Write the satirical version:"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.9,
        max_tokens=280
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    test_title = "Apple's 'new' polishing cloth is the same except $10 cheaper"
    test_description = "Apple quietly updated its polishing cloth pricing."
    for style_key in STYLE_PROMPTS:
        print(f"\n--- {style_key} ---")
        print(satirize(test_title, test_description, style=style_key))