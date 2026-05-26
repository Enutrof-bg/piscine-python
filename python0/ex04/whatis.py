import sys


try:
	assert len(sys.argv) >=2, "AssertionError: no argument is provided"


	assert len(sys.argv) == 2, "AssertionError: more than one argument is provided"

	val = sys.argv[1]

	assert val.isdigit(), "AssertionError: argument is not an integer"

	if int(val) % 2 == 0:
		print("I'm Even.")
	else:
		print("I'm Odd.")

except AssertionError as error:
	print(error)
