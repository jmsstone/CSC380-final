# For rn this is checklist on what to parse and remove
# And what is/isnt done

# Convert text to lowercase: Yes
# Tokenize comments : Semi done
# Remove non-English characters: Yes
# Remove punctuation: Yes
# Remove numbers: Yes (Maybe readd later but for now leave it)
# Remove special chars and emojis: Yes
# Remove URLs: Yes "[URL]"
# Remove usernames: Yes "[USER]"
# remove the "sexism2022_english-3553" :Yes
# Remove extra whitespace: Yes (Should be handled by join)
# hyphens like the me-and : no
# export cleaned dataset : easy but not until im 100% sure everything is good/atleast ready for small tests
# Take comments from CSV : Yes 

# If you think of anything else to add put it here this is just what i got off of reading those
# evil ass comments:
# Addition 1: 
# Addition 2:


# Example: 
# sexism2022_english-3553,"I agree with that but at the same time I know myself well 
# enough to say I can’t love a woman. The minute she begins to hit the wall and some hotter, 
# younger women enters the picture, it’s time for impulse control because I’m going to want that.",sexist,train


import nltk
import csv
from nltk.tokenize import word_tokenize

file = open("edos_labelled_data.csv","r")
data = csv.reader(file)

next(data) 


for row in data:
    comment = row[-3]
    label = row[-2]
    split = row[-1]

    # comment = "sexism2022_english-3246,Because i 😂😂🦡[USER] [URL]  rate humans on a scale for 🦫 attractivness like 90% of people i know IRL it just so happens women 🐲 are disgusted by me-and i dont even do it IRL ?,not sexist,train"
    # print("Original Comment: \n" + comment)


    comment = comment.lower()

    # remove [User] and [URL]
    comment = comment.replace("[user]", " ")
    comment = comment.replace("[url]", " ")

    words = word_tokenize(comment, preserve_line=True)
    cleanWords = []

    # remove non english chars
    for word in words:
        if word.isascii() and word.isalpha():
            cleanWords.append(word)

    cleanComment = " ".join(cleanWords)

    print("New Comment: \n" + cleanComment)


