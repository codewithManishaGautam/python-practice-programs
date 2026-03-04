# program to start alphabetically the words from a string provided by the 

my_str = input("Enter a string: ")

# breakdown the string into a list of words
words = [word.capitalize() for word in my_str.split()]

# sort the List
words.sort()

# display the sorted words

print("The sorted words are:")
for word in words:
    print(word)