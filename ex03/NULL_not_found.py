def NULL_not_found(object: any) -> int:
	if type(object) is not None:
		print(type(object))
		return 0
	else:
		print(type(object))
		return 1