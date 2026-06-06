from flask import Flask, request, render_template_string
from module import *
from cred import *

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>{{ title }}</title>

    <style>

        body{
            font-family: Arial;
            background:#f4f4f4;
            text-align:center;
            padding:40px;
        }

        .container{
            background:white;
            width:500px;
            margin:auto;
            padding:30px;
            border-radius:10px;
            box-shadow:0px 0px 10px gray;
        }

        input,select{
            width:90%;
            padding:10px;
            margin:10px;
        }

        button{
            background:green;
            color:white;
            border:none;
            padding:10px 20px;
            cursor:pointer;
        }

        h1{
            color:#333;
        }

        .result{
            margin-top:20px;
            font-size:22px;
            color:blue;
        }

    </style>
</head>

<body>

<div class="container">

<h1>{{ title }}</h1>

<form method="POST">

<input type="number"
       step="any"
       name="num1"
       placeholder="Enter First Number"
       required>

<input type="number"
       step="any"
       name="num2"
       placeholder="Enter Second Number"
       required>

<select name="operation">

<option value="add">Addition</option>
<option value="subtract">Subtraction</option>
<option value="multiply">Multiplication</option>
<option value="divide">Division</option>
<option value="modulus">Modulus</option>
<option value="power">Power</option>

</select>

<br>

<button type="submit">
Calculate
</button>

</form>

{% if result is not none %}
<div class="result">
Result = {{ result }}
</div>
{% endif %}

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def calculator():

    result = None

    if request.method == "POST":

        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])

        operation = request.form["operation"]

        if operation == "add":
            result = add(num1, num2)

        elif operation == "subtract":
            result = subtract(num1, num2)

        elif operation == "multiply":
            result = multiply(num1, num2)

        elif operation == "divide":
            result = divide(num1, num2)

        elif operation == "modulus":
            result = modulus(num1, num2)

        elif operation == "power":
            result = power(num1, num2)

    return render_template_string(
        HTML_PAGE,
        title=TITLE,
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)