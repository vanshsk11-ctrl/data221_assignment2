import string

input_filename = "sample-file.txt"

#Open's file and reads all the content inside
input_file = open(input_filename, "r")
text_content = input_file.read()

#Seperates each word and puts it in a list
raw_tokens = text_content.split()


#Initializes the lost to put in the clean tokens
clean_tokens = []

#For loop that cleans tokens(Makes the lower case and takes out all punctuation)
for raw_token in raw_tokens:
    lowercase_token = raw_token.lower()

    clean_token = lowercase_token.strip(string.punctuation)#From string library group of all punctuation

    alphabet_count = sum(1 for char in clean_token if char.isalpha())#Checks the total amount of characters of a word

    # Only adds to the loops if there is at least 2 characters
    if alphabet_count >= 2:
        clean_tokens.append(clean_token)

#Creates the list of bigrams
list_of_bigrams = list(zip(clean_tokens[:-1], clean_tokens[1:]))

bigram_frequency = {}
#For loop to count each valid bigram
for bigram in list_of_bigrams:
    if bigram not in bigram_frequency:
       bigram_frequency[bigram] = 1
    else:
        bigram_frequency[bigram] += 1

#Sorts the list from greatest to the least bigram frequencies
#Got from https://www.w3schools.com/python/python_lambda.asp
most_frequent_bigrams = sorted(bigram_frequency.items(),key=lambda x: x[1],reverse=True)[:5]


#Displays top bigram with the 5 highest bigrams
for bigram, frequency in most_frequent_bigrams:
    word1, word2 = bigram
    print(f"{word1} {word2} -> {frequency}")

#Closes the file
input_file.close()





