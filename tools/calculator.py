def calculator_tool(text):
    try:
        expression = text.split("calculate")[-1]
        return str(eval(expression))
    except:
        return "Calculation error"
