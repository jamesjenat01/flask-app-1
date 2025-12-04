from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-key")

# Conversion factors
CONVERSIONS = {
    ('cups', 'tbsp'): 16,
    ('tbsp', 'tsp'): 3,
    ('cups', 'ml'): 240,
    ('grams', 'oz'): 0.035274
}

def convert(amount, src_unit, dest_unit):
    if src_unit == dest_unit:
        return amount
    key = (src_unit, dest_unit)
    if key in CONVERSIONS:
        return amount * CONVERSIONS[key]
    key_inverse = (dest_unit, src_unit)
    if key_inverse in CONVERSIONS:
        return amount / CONVERSIONS[key_inverse]
    raise ValueError(f"No conversion path from {src_unit} to {dest_unit}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_route():
    try:
        amount = float(request.form['amount'])
        src = request.form['src_unit']
        dst = request.form['dest_unit']
        result = convert(amount, src, dst)
        return render_template('result.html', amount=amount, src=src, dst=dst, result=result)
    except Exception as e:
        flash(str(e))
        return redirect(url_for('index'))

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
