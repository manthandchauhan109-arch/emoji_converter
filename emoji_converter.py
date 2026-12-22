import sys

import demoji


class EmojiConverter:
    def emoji_to_text_converter(self, input_text):
        """Return a dictionary mapping emojis found in input_text to their descriptions."""
        return demoji.findall(input_text)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    converter = EmojiConverter()
    text = (
        "Then, we added more interesting complex relationships. "
        "🔜 implied that, after time, one thing would 👌🤦‍♂️lead to another. "
        "🤓🔜🗣️ means that “I’ll be able to talk soon.” "
        "We created a scale for asking “How do you feel?”: 😄😀🙂😕☹️😴❓"
    )
    emoji_to_text = converter.emoji_to_text_converter(text)
    print(emoji_to_text)
