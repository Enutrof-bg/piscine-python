import os
from tqdm import tqdm

def ft_tqdm(lst: range) -> None:

	progress = 0
	bar = ""
	size_column = os.get_terminal_size().columns
	padding = 41


	for i in lst:
		progress = i / len(lst) * 100 + 1

		bar_size = (size_column - padding)
		size_progress = bar_size * progress /100
		size_empty = bar_size - size_progress
	

		for p in range(bar_size):
			bar += " "
		bar += "\r"
		print(bar, end="")
		bar = ""
		
		bar += str(int(progress))
		bar += "%|"
		for j in range(int(size_progress)):
			bar += "█"
		for k in range(int(size_empty)):
			bar += " "
		bar += "| "
		bar += str(i + 1)
		bar += "/"
		bar += str(len(lst))
		bar += "\r"

		print(bar, end="")
		yield bar
