# Even or Odd

def even_or_odd(number):
  if number % 2 == 0:
    return "Even"
  else:
    return "Odd"

# Convert a Number to a String
def number_to_string(num):
    number_to_string = str(num)
    return number_to_string

# Remove String Spaces with the .strip

def no_space(x):
    return x.replace(" ", "")

# Vowel Count {Wanted to do all of them :) }

def get_count(sentence):
    vowels = "aeiouAEIOU"
    count = 0
    for char in sentence:
        if char in vowels:
            count += 1
    return count