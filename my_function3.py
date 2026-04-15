# This is funtion checkes the rating and return a category

def check_rating(rating):
    if rating >= 8:
        return "Excellent"
    elif rating >= 5:
        return "Good"
    else :
        return "Average"
    
# Testing the function
print(check_rating(9.8))
print(check_rating(6.5))
print(check_rating(3.5))