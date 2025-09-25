# a = 18
# b= 16
# # ==, !=, >, <, >=, <=
# # take 2 things and return True or False
# print(a>b)
# #logical operators
# #not: reversess the boolean value. so true becomes false
# is_raining = bool(input("Is it raining?: leave blank for false.  type something"))
# print(not is_raining)
# print(f"is it not raining?: {is_raining}")
# #and operators works on 2 boolean values
# is_raining = True
# is_sunny = True
# is_rainbow = is_raining and is_sunny
#
# # [and] truth table (a nad b)
# #                a       b result
# #                T      T  T
# #                T      F  F
# #                F      T  F
# #                F      F  F
# #sort of like multipling where 1 is T and 0 is F
#
#
# # or operatetors works on 2 boolean values.
#
# over_18 = False
# has_good_grades = False
#
# discount = over_18 or has_good_grades
# print(discount)
#
# # [or] truth table (a nad b)
# #                a       b result
# #                T      T  T
# #                T      F  T
# #                F      T  F
# #                F      F  F
#


print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()
temperature = int(input("Enter a temperature: "))
is_it_raining = False
snowing = True
if temperature >= 75 and not is_it_raining:
    print("Wear shorts and a t-shirt!")
else:
    if temperature <= 32 or snowing == True:
        print("Wear a heavy coat and boots!")
    else:
        print("Dress comfortably!")

# TODO: Create a variable called 'temperature' and assign it a number (try 80 first)
# TODO: Create a variable called 'is_raining' and assign it True or False
# TODO: Create a variable called 'is_snowing' and assign it True or False
# TODO: Write an if statement using 'and' and 'not': if temperature > 75 and not is_raining
# TODO: Inside the if, print "Wear shorts and a t-shirt!"
# TODO: Add an else statement
# TODO: Inside the else, write another if using 'or': if temperature <= 32 or is_snowing
# TODO: Inside that if, print "Wear a heavy coat and boots!"
# TODO: Add a final else that prints "Dress comfortably!"
# TODO: Test with different values:
#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=False

print("=" * 80)
print("SUBMISSION CHECKLIST:")
print("□ Challenge 1 (Grade Calculator) completed and tested with multiple values")
print("□ Challenge 2 (Weather Advisor) completed and tested with multiple scenarios")
print("□ All TODO comments have been replaced with working code")
print("□ Code runs without errors")
print("□ Output makes sense for the given inputs")
print("=" * 80)

print("Great work learning about comparison and logical operators!")
print("Remember: == (equal), != (not equal), <, >, <=, >=")
print("Remember: and (both true), or (at least one true), not (opposite)")

