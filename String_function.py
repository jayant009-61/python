# --------------------capitalize()-------------------

# print("hello".capitalize() )                #Converts the first character to uppercase


#-------------------casefold()-------------------

# print('HELLO'.casefold())                   #Converts string to lowercase, more aggressive than lower()


#-------------------center(width)-------------------

# print('hi'.center(50))                      #Centers the string in a field of given width


#-------------------count(sub)-------------------

# print('banana'.count('a'))                   #Returns the number of occurrences of a substring


#-------------------endswith(suffix)-------------------

# print('hello'.endswith('o'))                 #Returns True if string ends with the specified suffix


# -------------------find(sub)-------------------

# print('hello'.find('l'))                      #Returns the lowest index of the substring


# -------------------format()-------------------

# print('My name is {}'.format('John'))          #Formats the string using placeholders


# -------------------isalnum()-------------------

# print('abc123'.isalnum())                     #Returns True if all characters are alphanumeric


# -------------------isalpha()-------------------

# print('abc'.isalpha())                        #Returns True if all characters are alphabetic


# -------------------isdigit()-------------------

# print('123'.isdigit())                        #Returns True if all characters are digits


# -------------------join(iterable)-------------------

# print('-'.join(['a', 'b']))                    #Concatenates iterable elements with the string as separator


# -------------------lower()-------------------

# print('HELLO'.lower())                         #Converts all characters to lowercase


# -------------------replace(old, new)-------------------

# print('hello'.replace('l', 'x'))               #Replaces occurrences of a substring with another


# -------------------split(sep)-------------------

# print('a,b,c'.split(',') )                    #Splits string at separator


# -------------------strip()-------------------

# print('  hello  '.strip())                    #Removes leading and trailing whitespace


# -------------------upper()-------------------
 
# print('hello'.upper())                       #Converts all characters to uppercase 


#------------------center()-------------------

# print("hello world".center(20))              #align item in center


#----------------encode()--------------------

# print('hello'.encode())                      #its convert into bytes which return #b'hello 


#---------------expandtabs()----------------

# print('hello\tworld'.expandtabs(5))          #to use expandtabs u have to use \t then it gave space


#--------------format()--------------------

# a= "For only {price:.2f} dollars!"
# print(a.format(price = 49))


#--------------format_map()---------------

print('hello'.format_map(20))