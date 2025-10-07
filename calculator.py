#простой калькулятор
def add(a,b):
return a+b

def subtract(a,b):
return a-b

def multiplay(a,b):
return a*b

def divide(a,b):
if b!=0:
return a/b
esle:
return "оштбка деления на ноль"

# основная программа 
printf("простой калькулятор")
printf("доступные операции : + - * /")

def get_number(prompt):
while True:
try:
	return float(input(prompt))
expert ValueError:
print("ошибка: введите число")
