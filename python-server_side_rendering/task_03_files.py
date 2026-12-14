#!/usr/bin/python3
import csv
import json
from flask import Flask, render_template, request

app = Flask(__name__)


def read_json(path):
    with open(path, 'r') as f:
        return json.load(f)


def read_csv(path):
    with open(path, 'r', newline='') as f:
        return list(csv.DictReader(f))


@app.route('/products')
def products():
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source == 'json':
        data = read_json('products.json')
    elif source == 'csv':
        data = read_csv('products.csv')
    else:
        return render_template('product_display.html', error='Wrong source')

    if product_id is not None:
        data = [p for p in data if str(p['id']) == product_id]
        if not data:
            return render_template('product_display.html',
                                   error='Product not found')

    return render_template('product_display.html', products=data)


if __name__ == '__main__':
    app.run(debug=False, port=5000)
