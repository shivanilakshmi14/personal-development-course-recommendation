from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# Course recommendation based on age
def get_courses(age):
    if age < 15:
        return [
            "Scratch Programming",
            "Basic English",
            "Communication"
        ]
    elif age <= 18:
        return [
            "Python Basics",
            "Web Development",
            "Git & GitHub"
        ]
    elif age <= 22:
        return [
            "Data Structures",
            "Docker",
            "Cloud Computing"
        ]
    elif age <= 30:
        return [
            "AWS Cloud",
            "DevOps",
            "AI & Machine Learning"
        ]
    else:
        return [
            "Leadership",
            "Project Management",
            "AI for Professionals"
        ]


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    age = int(request.form['age'])

    session['name'] = name
    session['age'] = age
    session['courses'] = get_courses(age)
    session['cart'] = []

    return redirect(url_for('courses'))


@app.route('/courses')
def courses():
    if 'courses' not in session:
        return redirect(url_for('home'))

    return render_template(
        "courses.html",
        name=session['name'],
        courses=session['courses']
    )


@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    course = request.form['course']

    cart = session.get('cart', [])

    if course not in cart:
        cart.append(course)

    session['cart'] = cart

    return redirect(url_for('cart'))


@app.route('/cart')
def cart():
    return render_template(
        "cart.html",
        cart=session.get('cart', [])
    )


@app.route('/profile')
def profile():
    return render_template(
        "profile.html",
        name=session.get('name'),
        age=session.get('age'),
        cart=session.get('cart', [])
    )


if __name__ == '__main__':
    app.run(debug=True)