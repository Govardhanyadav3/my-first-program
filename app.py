import os
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<title>Calculator</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 340px; margin: 40px auto; padding: 20px; border: 1px solid #ddd; border-radius: 10px; }
  input, select, button { width: 100%; padding: 10px; margin: 6px 0; font-size: 16px; box-sizing: border-box; }
  button { background: #2563eb; color: #fff; border: none; border-radius: 6px; cursor: pointer; }
  .result { margin-top: 14px; font-size: 18px; font-weight: bold; }
</style>
<h2>Basic Calculator</h2>
<form method="post">
  <input type="number" step="any" name="a" placeholder="First number" required value="{{ a }}">
  <select name="op">
    <option value="+" {% if op == '+' %}selected{% endif %}>+</option>
    <option value="-" {% if op == '-' %}selected{% endif %}>-</option>
    <option value="*" {% if op == '*' %}selected{% endif %}>×</option>
    <option value="/" {% if op == '/' %}selected{% endif %}>÷</option>
  </select>
  <input type="number" step="any" name="b" placeholder="Second number" required value="{{ b }}">
  <button type="submit">Calculate</button>
</form>
{% if result is not none %}
  <div class="result">Result: {{ result }}</div>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def index():
    a = b = ""
    op = "+"
    result = None
    if request.method == "POST":
        a = request.form.get("a", "")
        b = request.form.get("b", "")
        op = request.form.get("op", "+")
        try:
            x, y = float(a), float(b)
            if op == "+":
                result = x + y
            elif op == "-":
                result = x - y
            elif op == "*":
                result = x * y
            elif op == "/":
                result = "Cannot divide by zero" if y == 0 else x / y
        except ValueError:
            result = "Invalid numbers"
    return render_template_string(HTML, a=a, b=b, op=op, result=result)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

