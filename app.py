from flask import Flask, render_template, request, url_for
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('form.html')


@app.route('/result', methods=['POST'])
def result():
    try:
        items = []
        categories = {}
        n = int(request.form['n'])

        for i in range(n):
            name = request.form[f'name{i}']
            amount = float(request.form[f'amount{i}'])
            category = request.form[f'category{i}']

            items.append({
                "name": name,
                "amount": amount,
                "category": category
            })

            # Category-wise sum
            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

        total = sum(categories.values())

        # Highest spending category
        max_category = max(categories, key=categories.get)

        # GRAPH
        if not os.path.exists('static'):
            os.makedirs('static')

        plt.figure()
        plt.pie(categories.values(), labels=categories.keys(), autopct='%1.1f%%')
        plt.title("Expense Distribution")

        graph_path = os.path.join('static', 'graph.png')
        plt.savefig(graph_path)
        plt.close()

        return render_template(
            'result.html',
            items=items,
            total=total,
            max_category=max_category,
            graph=True
        )

    except:
        return "Invalid Input! Please enter correct values."


if __name__ == '__main__':
    app.run(debug=True)