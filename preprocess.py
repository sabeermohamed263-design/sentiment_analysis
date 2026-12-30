## importing libraries
import nltk

nltk.download("stopwords") #stop words in english
nltk.download("wordnet") # vacabulary for lemmatization
nltk.download("punkt")  # tokenzier rule
nltk.download("punkt_tab")

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import re

def process_review(review):
    #convert the review into lower case
    review_lower=review.lower()

    #remove punctuation, number and convert contractions into normal form 
    text=re.sub(r"n't\b"," not",review_lower)  #dosen't convert into does not
    text=re.sub(r"[^a-z\s]","",text) # remove anything other than alphates and single whitespace
    text=re.sub(r"\s+"," ",text).strip() # replace excessive white space with single white space

    #tokenize the review : convert sentences into word
    words=word_tokenize(text)

    #remove stop words
    stop_words=set(stopwords.words("english"))-{"not","no","nor"}
    stop_words_removed=[word for word in words if word not in stop_words]

    #lemmatization
    lemmatizer=WordNetLemmatizer()
    lemmatized_tokens=[lemmatizer.lemmatize(token,pos="n") for token in stop_words_removed]

    #put together left over words
    return" ".join(lemmatized_tokens)

if __name__=="__main__":
    print(process_review("the product works very well!!"))

    