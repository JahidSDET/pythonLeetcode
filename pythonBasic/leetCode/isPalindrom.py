def isPalindrom(s):
    S = s.lower().replace(" ", "")
    return S == S[::-1]
print(isPalindrom("A man a plan a canal Panama"))