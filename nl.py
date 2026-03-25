import nltk
nltk.download('punkt')
nltk.download('stopwords')
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string
text = "This is a simple example of text tokenization!"
words = word_tokenize(text.lower())
words = [w for w in words if w not in string.punctuation]
stop_words = set(stopwords.words('english'))
filtered_words = [w for w in words if w not in stop_words]
print(filtered_words)