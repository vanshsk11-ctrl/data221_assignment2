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

    alphabet_count = sum(1 for character in clean_token if character.isalpha())#Checks the total amount of characters of a word

    #Only adds to the loops if there is at least 2 characters
    if alphabet_count >= 2:
        clean_tokens.append(clean_token)

word_count_frequency = {} #Initialzies a dictionary
#For loop to count of each valid word
for token in clean_tokens:
    if token not in word_count_frequency:
        word_count_frequency[token] = 1
    else:
        word_count_frequency[token] += 1

#Sorts the list from greatest to the least word frequencies
#Got from https://www.w3schools.com/python/python_lambda.asp
most_frequent_words = sorted(word_count_frequency.items(),key=lambda x: x[1],reverse=True)[:10] #Lambda function essentially lets the dictionary sort from the key rather than the value

#Displays 10 most frequent words words
for words, frequency in most_frequent_words:
    print(f"{words} -> {frequency}")

#Close input file
input_file.close()