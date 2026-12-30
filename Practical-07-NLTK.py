
import nltk

# Download required resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('stopwords')
nltk.download('wordnet')

from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk import pos_tag
from nltk import CFG, ChartParser
from nltk.corpus import wordnet

text = "Students are learning artificial intelligence."

# 1. Tokenization
tokens = word_tokenize(text)
print("Tokens:", tokens)

# 2. Stemming
stemmer = PorterStemmer()
words = ["playing", "played", "plays"]
stems = [stemmer.stem(word) for word in words]
print("Stemming:", stems)

# 3. Part of Speech Tagging
print("POS Tagging:", pos_tag(tokens))

# 4. Parsing
grammar = CFG.fromstring("""
S -> NP VP
NP -> 'John'
VP -> V NP
V -> 'likes'
NP -> 'Python'
""")

parser = ChartParser(grammar)

print("Parsing:")
for tree in parser.parse(['John', 'likes', 'Python']):
    print(tree)

# 5. Semantic Reasoning
word = wordnet.synsets("computer")
print("Word Meaning:")
if word:
    print(word[0].definition())

# 6. Simple Text Classification
def classify(sentence):
    if "learning" in sentence.lower():
        return "Educational Text"
    else:
        return "General Text"

print("Classification:", classify(text))
