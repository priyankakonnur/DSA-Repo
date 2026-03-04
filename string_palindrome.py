def palindrome(text):
    reverse=""
    for char in text:
        
        reverse=char+reverse
        
    return reverse

text=input("enter string")
rev=palindrome(text)
if rev==text:
    print("palindrome")
else:
    print("not palindrome")