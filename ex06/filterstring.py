from ft_filter import ft_filter 
import sys

def is_longer(word):
	return len(word) > int(sys.argv[2])

if __name__ == "__main__":

	try:
		assert len(sys.argv) == 3, "AssertionError: the arguments are bad"
			
		sentence = sys.argv[1]
		size_arg = sys.argv[2]

		word_list = sentence.split()
		filtered_word = ft_filter(is_longer, word_list)
			
		x = lambda a : tuple(a)
		print(x(filtered_word))
	except AssertionError as error:
		print(error)