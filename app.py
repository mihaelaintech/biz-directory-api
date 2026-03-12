from flask import Flask, jsonify, request
from flask_cors import CORS
from textblob import TextBlob

app = Flask(__name__)
CORS(app)

businesses = [
    {
        "id": 1,
        "name": "Pizza Place",
        "city": "Coleraine",
        "address": "12 Main Street",
        "state": "Northern Ireland",
        "postal_code": "BT52 1AA",
        "stars": 4,
        "review_count": 10
    },
    {
        "id": 2,
        "name": "Wine Lake",
        "city": "Ballymoney",
        "address": "8 Market Square",
        "state": "Northern Ireland",
        "postal_code": "BT53 6AA",
        "stars": 5,
        "review_count": 7
    },
    {
        "id": 3,
        "name": "Beer Tavern",
        "city": "Ballymena",
        "address": "22 Church Road",
        "state": "Northern Ireland",
        "postal_code": "BT43 5AA",
        "stars": 4,
        "review_count": 12
    },
    {
        "id": 4,
        "name": "Coffee Corner",
        "city": "Portrush",
        "address": "5 Seaview Avenue",
        "state": "Northern Ireland",
        "postal_code": "BT56 8AA",
        "stars": 5,
        "review_count": 5
    },
    {
        "id": 5,
        "name": "Tech Hub",
        "city": "Belfast",
        "address": "101 Innovation Street",
        "state": "Northern Ireland",
        "postal_code": "BT1 2AA",
        "stars": 4,
        "review_count": 18
    },
    {
        "id": 6,
        "name": "Book Haven",
        "city": "Derry",
        "address": "14 Library Lane",
        "state": "Northern Ireland",
        "postal_code": "BT48 7AA",
        "stars": 5,
        "review_count": 9
    },
    {
        "id": 7,
        "name": "Gadget Store",
        "city": "Lisburn",
        "address": "3 Bridge Street",
        "state": "Northern Ireland",
        "postal_code": "BT28 1AA",
        "stars": 4,
        "review_count": 14
    }
]

names_cycle = [
    "Selena", "John", "Emily", "Mary", "Michael",
    "Richard", "Jessica", "David", "Sarah", "Daniel"
]

sample_texts = [
    "Amazing food and very friendly staff.",
    "The service was terrible and very slow.",
    "The restaurant is in the city centre.",
    "Excellent coffee and lovely atmosphere.",
    "Bad experience and disappointing service.",
    "The business is open every day.",
    "Fantastic quality and great customer care.",
    "Awful food and rude staff.",
    "The shop is near the train station.",
    "Really good experience and quick service."
]


def get_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"


def generate_reviews(n):
    reviews_list = []

    for i in range(n):
        review_text = sample_texts[i % len(sample_texts)]

        reviews_list.append({
            "name": names_cycle[i % len(names_cycle)],
            "text": review_text,
            "stars": 4 + (i % 2),
            "date": f"2026-03-{(i % 28) + 1:02d}",
            "funny": 0,
            "useful": 4,
            "cool": 1,
            "sentiment": get_sentiment(review_text)
        })

    return reviews_list


reviews = {
    1: generate_reviews(10),
    2: generate_reviews(7),
    3: generate_reviews(12),
    4: generate_reviews(5),
    5: generate_reviews(18),
    6: generate_reviews(9),
    7: generate_reviews(14)
}


@app.route('/api/businesses', methods=['GET'])
@app.route('/api/v1.0/businesses', methods=['GET'])
def get_businesses():
    page_num = int(request.args.get('pn', 1))
    page_size = 3

    start = (page_num - 1) * page_size
    end = start + page_size

    return jsonify(businesses[start:end])


@app.route('/api/businesses/<int:id>', methods=['GET'])
@app.route('/api/v1.0/businesses/<int:id>', methods=['GET'])
def get_one_business(id):
    for business in businesses:
        if business["id"] == id:
            return jsonify(business)

    return jsonify({"error": "Business not found"}), 404


@app.route('/api/businesses/<int:id>/reviews', methods=['GET'])
@app.route('/api/v1.0/businesses/<int:id>/reviews', methods=['GET'])
def get_reviews(id):
    if id not in reviews:
        return jsonify({"error": "Business not found"}), 404

    return jsonify(reviews[id])


@app.route('/api/businesses/<int:id>/reviews', methods=['POST'])
@app.route('/api/v1.0/businesses/<int:id>/reviews', methods=['POST'])
def add_review(id):
    if id not in reviews:
        return jsonify({"error": "Business not found"}), 404

    review_text = request.form.get("text", "")
    sentiment = get_sentiment(review_text)

    new_review = {
        "name": request.form.get("name", ""),
        "text": review_text,
        "stars": int(request.form.get("stars", 5)),
        "date": request.form.get("date", ""),
        "funny": 0,
        "useful": 1,
        "cool": 2,
        "sentiment": sentiment
    }

    reviews[id].append(new_review)

    for business in businesses:
        if business["id"] == id:
            business["review_count"] += 1
            break

    return jsonify(new_review), 201


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)