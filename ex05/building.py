import sys
import string

def ft_count(text: str) :
	"""Parse the argument provided and check each character and count"""
	alpha_upper = 0
	alpha_lower = 0
	punctuation = 0
	digit = 0
	space = 0
	count = 0
	
	for i in text:
		count += 1
		if i.islower():
			alpha_lower += 1
		if i.isupper():
			alpha_upper += 1
		if i.isdigit():
			digit += 1
		if i.isspace():
			space += 1
		if i in string.punctuation:
			punctuation += 1

	print(alpha_upper, end=" ")
	print("upper letters")

	print(alpha_lower, end=" ")
	print("lower letters")
	
	print(punctuation, end=" ")
	print("punctuation marks")

	print(space, end=" ")
	print("spaces")

	print(digit, end=" ")
	print("digits")
	pass

if __name__ == "__main__":

	if len(sys.argv) == 1:
		print("Please, provide an argument")
		val = input()
		ft_count(val)
		sys.exit()

	try:
		assert len(sys.argv) == 2, "Assertion Error: too many argument provided"
		val = str(sys.argv[1])
		ft_count(val)
	except AssertionError as error:
		print(error)
		sys.exit()
