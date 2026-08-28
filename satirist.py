import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def satirize(title, description, style="deadpan"):
    style_prompts = {
        "deadpan": "in the deadpan, absurdist style of The Onion",
        "sarcastic": "with a heavily sarcastic, eye-rolling tone",
        "punny": "packed with puns and wordplay, upbeat and silly"
    }
    style_instruction = style_prompts.get(style, style_prompts["deadpan"])

    prompt = f"""You are a satirical news writer. Rewrite the following real news headline and description as a funny, satirical news article {style_instruction}.

    Keep it short (3-4 sentences). Do not be mean-spirited, offensive, or make up harmful claims about real people. Keep the core topic recognizable — the humor should come from exaggeration and absurdity, not from misinformation.

    Real headline: {title}
    Real description: {description}

    Write the satirical version:"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.9,
        max_tokens=200
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    test_title = "Apple's 'new' polishing cloth is the same except $10 cheaper"
    test_description = "Apple quietly updated its polishing cloth pricing."
    result = satirize(test_title, test_description, style="deadpan")
    print(result)