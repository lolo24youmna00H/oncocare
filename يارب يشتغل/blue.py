from flask import Flask, render_template, request

app = Flask(__name__)

# IPA categories
IPA_CATEGORIES = {
    "plosives": ["p", "b", "t", "d", "k", "g"],
    "fricatives": ["f", "v", "s", "z", "h"],
    "nasals": ["m", "n", "ŋ"],
    "liquids": ["l", "r"],
    "vowels": ["i", "ɪ", "e", "ɛ", "a", "ɑ", "o", "ɔ", "u", "ʊ"]
}

# Examples
EXAMPLES = {
    "plosives": {
        "p": ("pat", "Pat the cat."),
        "b": ("bat", "The bat is big."),
        "t": ("tap", "Tap the table."),
        "d": ("dog", "The dog is happy."),
        "k": ("cat", "The cat is cute."),
        "g": ("go", "Go to school.")
    },
    "fricatives": {
        "f": ("fat", "The fat cat sleeps."),
        "v": ("vat", "The vat is full."),
        "s": ("sun", "The sun is bright."),
        "z": ("zoo", "We went to the zoo."),
        "h": ("hat", "He wears a hat.")
    },
    "nasals": {
        "m": ("mat", "The mat is clean."),
        "n": ("net", "The net is strong."),
        "ŋ": ("sing", "They sing a song.")
    },
    "liquids": {
        "l": ("lip", "Her lip hurts."),
        "r": ("red", "The apple is red.")
    },
    "vowels": {
        "i": ("see", "I see the sea."),
        "ɪ": ("sit", "Sit down."),
        "e": ("bed", "Go to bed."),
        "ɛ": ("pet", "The pet is cute."),
        "a": ("cat", "The cat ran."),
        "ɑ": ("car", "The car is fast."),
        "o": ("go", "Go home."),
        "ɔ": ("law", "The law is strict."),
        "u": ("boot", "Wear your boots."),
        "ʊ": ("book", "Read the book.")
    }
}

def get_category(symbol):
    for category, sounds in IPA_CATEGORIES.items():
        if symbol in sounds:
            return category
    return None

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        ipa_symbol = request.form.get("ipa", "").strip()

        if not ipa_symbol:
            error = "Please enter an IPA symbol."
        else:
            category = get_category(ipa_symbol)
            if category and ipa_symbol in EXAMPLES.get(category, {}):
                word, sentence = EXAMPLES[category][ipa_symbol]
                result = {
                    "symbol": ipa_symbol,
                    "category": category,
                    "word": word,
                    "sentence": sentence
                }
            else:
                error = "IPA symbol not found."

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=False)
    