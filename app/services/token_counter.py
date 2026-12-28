def count_token(text):
    words=len(text.split())
    characters=len(text)

    estimated_tokens=characters//4

    result = {
    "characters": characters,
    "words": words,
    "estimated_tokens": estimated_tokens
    }

    print("DEBUG:",type(result))

    return result