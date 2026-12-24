numbers = list(map(int,input("Enter numbers :").split()))
even_numbers = 0
odd_numbers = 0
for i in numbers:
        if i % 2 == 0:
            even_numbers += i
            
        else:
            odd_numbers += i
            
print("odd_numbers:" , odd_numbers)  
print("even_numbers:",even_numbers) 
        