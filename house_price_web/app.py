from flask import Flask, render_template, request
from model import predict_price

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    bed = int(request.form['bedrooms'])
    bath = int(request.form['bathrooms'])
    floor = float(request.form['floor'])
    land = float(request.form['land'])

    result = predict_price(bed, bath, floor, land)

    return render_template('result.html', price=result)

if __name__ == '__main__':
    app.run(debug=True)