import sys

def print_lst(lst):
	print(*lst)

def decode(sentence):

	morse = {' ': '/',
        '0': '-----',
        '1': '.----',
        '2': '..---',
        '3': '...--',
        '4': '....-',
        '5': '.....',
        '6': '-....',
        '7': '--...',
        '8': '---..',
        '9': '----.',
        'A': '.-',
        'B': '-...',
        'C': '-.-.',
        'D': '-..',
        'E': '.',
        'F': '..-.',
        'G': '--.',
        'H': '....',
        'I': '..',
        'J': '.---',
        'K': '-.-',
        'L': '.-..',
        'M': '--',
        'N': '-.',
        'O': '---',
        'P': '.--.',
        'Q': '--.-',
        'R': '.-.',
        'S': '...',
        'T': '-',
        'U': '..-',
        'V': '...-',
        'W': '.--',
        'X': '-..-',
        'Y': '-.--',
        'Z': '--..'
		}

	code = []
	sentence = sentence.upper()
	isValid = True

	try:
		for c in sentence:
			if c in morse:
				code.append(morse[c])
			else:
				isValid = False
			assert isValid == True,"AssertionError: the arguments are bad"
		print_lst(code)
	except AssertionError as error:
		print(error)

if __name__ == "__main__":
	try:
		assert len(sys.argv) >= 2, "AssertionError: no argument is provided"
		assert len(sys.argv) == 2, "AssertionError: more than one argument is provided"
		decode(sys.argv[1])
	except AssertionError as error:
		print(error)