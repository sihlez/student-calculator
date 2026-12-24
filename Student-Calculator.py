import math
mark1 = int(input("Enter 1st mark: "))
mark2 = int(input("Enter nd mark: "))
mark3 = int(input("Enter 3rd mark: "))
ave_mark = round((mark1 + mark2 + mark3)/3)

print("Average Mark: " + str( ave_mark))
	
if ave_mark >= 50:
 print("Congratulations,you passed!")
else:
 print("Sorry you failed")

if ave_mark >= 80:
 print("Level 7: Outstanding achievement")
elif ave_mark >= 70:
 print("Level 6: Meritorious achievement")
elif ave_mark >= 60:
 print("Level 5: Substantial achievement")
elif ave_mark >= 50:
 print("Level 4: Moderate achievement")
elif ave_mark >= 40:
 print("Level 3: Adequate achievement")
elif ave_mark >= 30:
 print("Level 2: Elementary achievement")
else: 
 print("Level 1: Not achieved")
