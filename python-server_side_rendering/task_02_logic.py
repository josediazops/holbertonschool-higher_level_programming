#!/usr/bin/python3
import json
from flask import Flask, render_template

app = Flask(__name__)


@app.route('/items')
def items():
    with open('items.json', 'r') as f:
        data = json.load(f)
    return render_template('items.html', items=data.get('items', []))


if __name__ == '__main__':
    app.run(debug=False, port=5000)
