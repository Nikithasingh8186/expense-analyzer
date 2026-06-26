import os

from flask import Flask, render_template, request
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
GRAPH_PATH = os.path.join(STATIC_DIR, "graph.png")


def analyze_expenses(expenses):
    categories = {}
    total = 0.0

    for expense in expenses:
        name = (expense.get("name") or "").strip()
        amount = float(expense.get("amount", 0))
        category = (expense.get("category") or "").strip()

        if not name or not category:
            raise ValueError("Each expense needs a name and a category.")
        if amount < 0:
            raise ValueError("Amounts cannot be negative.")

        categories[category] = categories.get(category, 0.0) + amount
        total += amount

    if not categories:
        raise ValueError("Please enter at least one expense.")

    highest_category = max(categories, key=categories.get)
    return {
        "total": round(total, 2),
        "category_totals": {k: round(v, 2) for k, v in sorted(categories.items())},
        "highest_category": highest_category,
    }


def create_chart(category_totals):
    if not os.path.exists(STATIC_DIR):
        os.makedirs(STATIC_DIR)

    labels = list(category_totals.keys())
    values = list(category_totals.values())

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title("Expense Distribution")
    ax.axis("equal")
    fig.tight_layout()
    fig.savefig(GRAPH_PATH)
    plt.close(fig)


@app.route("/")
def home():
    return render_template("form.html")


@app.route("/result", methods=["POST"])
def result():
    try:
        form_data = request.form
        try:
            n = int(form_data.get("n", 0))
        except ValueError as exc:
            raise ValueError("Please enter a valid number of expenses.") from exc

        items = []
        for i in range(max(1, n)):
            name = (form_data.get(f"name{i}", "") or "").strip()
            amount_value = (form_data.get(f"amount{i}", "") or "").strip()
            category = (form_data.get(f"category{i}", "") or "").strip()

            if not name and not amount_value and not category:
                continue

            amount = float(amount_value) if amount_value else 0.0
            items.append({"name": name, "amount": amount, "category": category})

        if not items:
            raise ValueError("Please enter at least one expense.")

        summary = analyze_expenses(items)
        create_chart(summary["category_totals"])

        return render_template(
            "result.html",
            items=items,
            summary=summary,
            graph=True,
        )
    except ValueError as exc:
        return render_template("form.html", error=str(exc))


if __name__ == "__main__":
    app.run(debug=True)