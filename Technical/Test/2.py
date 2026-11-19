'''
Write a program to check whether two given strings are anagrams of each other.

Anagrams contain the same characters with the same frequency, but in a different order.
Input:
String 1: listen
String 2: silent

Output: Anagram


Do not use sorted().
'''

def anagram(string1, string2):

    if len(string1) != len(string2):
        print("Not Anagram")
    else:
        for char in string1:
            if string1.count(char) != string2.count(char):
                print("Not Anagram")
                break
        else:
            print("Anagram")

anagram("listen","silent")
