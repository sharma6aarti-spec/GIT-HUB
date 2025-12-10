
rect = Rectangle(width=10, height=5)

print(f"\nShape: {rect}")
print(f"Area: {rect.calculate_area()}")           
print(f"Perimeter: {rect.calculate_perimeter()}") 

sq = Square(side_length=7)

print(f"\nShape: {sq}")

print(f"Area (inherited): {sq.calculate_area()}")           
print(f"Perimeter (inherited): {sq.calculate_perimeter()}")


print(f"Diagonal (specific): {sq.calculate_diagonal():.2f}") 