import palindrome as p
text=input("Enter a text: ")
longest=""
for i in range(len(text)):
	for j in range(i+1, len(text)+1):
		sub=text[i:j]
		if(p.ispalindrome(sub) and len(sub)>len(longest)):
			longest=sub
print("Longest palindrome substring of string ",text," is ",longest)

