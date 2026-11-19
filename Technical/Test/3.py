'''
Longest Palindromic Substring
Write a program to find the longest palindromic substring in a given string.
Input: babad
Output: bab


Note: aba is also a valid answer.
'''

def longest_substring(s):
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        char_set.add(s[right])

        max_length = max(max_length, right - left + 1)

    return max_length

s = input("Enter a string: ")
print("Length of longest substring:", longest_substring(s))
