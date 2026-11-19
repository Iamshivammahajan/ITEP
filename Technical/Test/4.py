'''Write a program to compress a string by replacing consecutive repeated characters with the character followed by its frequency.
Input: aaabbccccdaa

Output: a3b2c4d1a2'''

def compress_string(s):
    result = ""
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result += s[i - 1] + str(count)
            count = 1
    
    if s:
        result += s[-1] + str(count)

    return result


# Main program
s = input("Enter a string: ")
print(f"Compressed string: {compress_string(s)}")