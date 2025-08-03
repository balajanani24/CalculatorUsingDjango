from django.shortcuts import render
import numexpr
import re

def sanitize_input(input_string):
    # Allow only numbers, operators (+, -, *, /), and parentheses
    pattern = r'^[\d\s\+\-\*/\(\)\.]+$'
    if re.match(pattern, input_string):
        return input_string
    else:
        raise ValueError("Invalid input")

def index(request):
    return render(request, 'calculator/index.html')

def calculate(request):
    if request.method == 'POST':
        inputBox = request.POST.get('inputBox', '').strip()  # Get the input expression
        print(f"Received input: '{inputBox}'")  
        try:
            # Check for empty input
            if not inputBox.strip():
                raise ValueError("Error")

            # Sanitize input
            sanitized_input = sanitize_input(inputBox)

            # Safely evaluate the expression
            result = numexpr.evaluate(sanitized_input)
        except ValueError as e:
            result = f"Error"
        except Exception as e:
            result = f"Error"

        return render(request, 'calculator/index.html', {
            'expression': inputBox,
            'result': result,
        })

    return render(request, 'calculator/index.html')
