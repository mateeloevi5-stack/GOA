class TextFormatter:
    @staticmethod
    def clean_text(text):
        return text.strip().lower()

    @staticmethod
    def count_words(text):
        return len(text.split())