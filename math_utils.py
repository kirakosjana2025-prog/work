import math


"выдает True, если число простое, False, если число составное, 1 простым числом не является"
def is_prime(x: int) -> bool:
	for i in range(2, round(math.sqrt(x)) + 1):
		if x % i == 0:
			return False
	return x > 1


"возвращает факториал заданного числа, если число меньше 0 вызывает ошибку, факториал нуля 1"
def factorial(x: int) -> int:
	if x == 0:
		return 1
	if x < 0:
		return "ошибка"
	return x * factorial(x - 1)
	

"возвращает число фибоначи по намеру, который передан в функцию, нулевому номеру соответствует 0, первому номеру - 1"
def fibonacci(x: int) -> int:
	if x == 0:
		return 0
	if x == 1:
		return 1
	return fibonacci(x - 1) + fibonacci(x  - 2)
	
if __name__ == '__main__':
	print("Тестирование функций модуля math_utils:")
	print(f"is_prime(7) = {is_prime(7)}")
	print(f"is_prime(10) = {is_prime(10)}")
	print(f"factorial(5) = {factorial(5)}")
	print(f"fibonacci(10) = {fibonacci(10)}") 
