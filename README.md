# Ex.05 Complex Problem: Restaurant Website
## Date:03.12.2026

## AIM:
To develop a static Restaurant website to display the food items and services provided by them.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in Localhost.

## PROGRAM:
```

index.html

<head>
    <title>Royal Breeze | Home</title>
    <link rel="stylesheet" href="{% static 'myapp/style.css' %}">
</head>
<body>
    <header class="site-header">
        <a class="logo" href="{% url 'royalbreeze' %}">ROYAL <span>BREEZE</span></a>
        <nav>
            <a class="active" href="{% url 'royalbreeze' %}">Home</a>
            <a href="{% url 'menu' %}">Menu</a>
            <a href="{% url 'contact' %}">Contact</a>
            <a href="{% url 'team' %}">Our team</a>
        </nav>
    </header>

    <main>
        <section class="hero">
            <div class="hero-content">
                <p class="eyebrow">GOOD FOOD • GOOD MOOD</p>
                <h1>Welcome to<br><span>Royal Breeze</span></h1>
                <p>Freshly prepared food, friendly service and a place to enjoy every meal.</p>
                <a class="btn" href="{% url 'menu' %}">View our menu</a>
            </div>
        </section>

        <section class="section about">
            <div>
                <p class="eyebrow">A LITTLE ABOUT US</p>
                <h2>Food made with care</h2>
                <p>At Royal Breeze, we believe that a good meal brings people together. We serve a mix of favourite Indian dishes and tasty treats in a comfortable place.</p>
                <p>Visit us with your family and friends and enjoy a relaxed dining experience.</p>
            </div>
            <img class="about-image" src="{% static 'myapp/restaurant.jpg' %}" alt="Restaurant dining area">
        </section>

        <section class="section soft-bg">
            <p class="eyebrow center">FROM OUR KITCHEN</p>
            <h2 class="center">Popular dishes</h2>

            <div class="food-grid">
                <article class="food-card">
                    <img src="{% static 'myapp/biryani.jpg' %}" alt="Chicken biryani">
                    <div class="card-info">
                        <h3>Chicken Biryani</h3>
                        <p>Flavourful rice with spices</p>
                        <strong>₹220</strong>
                    </div>
                </article>

                <article class="food-card">
                    <img src="{% static 'myapp/dosa.jpg' %}" alt="Masala dosa">
                    <div class="card-info">
                        <h3>Masala Dosa</h3>
                        <p>Crispy dosa with potato masala</p>
                        <strong>₹100</strong>
                    </div>
                </article>

                <article class="food-card">
                    <img src="{% static 'myapp/dessert .jpg' %}" alt="Dessert">
                    <div class="card-info">
                        <h3>Sweet Dessert</h3>
                        <p>A little treat after your meal</p>
                        <strong>₹120</strong>
                    </div>
                </article>
            </div>

            <p class="center"><a class="text-link" href="{% url 'menu' %}">See the full menu →</a></p>
        </section>
    </main>

    <footer>
        <p>© 2026 Royal Breeze Restaurant. Student project website.</p>
    </footer>
</body>
</html>

contact.html

<head>
    <title>Royal Breeze | Contact</title>
    <link rel="stylesheet" href="{% static 'myapp/style.css' %}">
</head>
<body>
    <header class="site-header">
        <a class="logo" href="{% url 'royalbreeze' %}">ROYAL <span>BREEZE</span></a>
        <nav>
            <a href="{% url 'royalbreeze' %}">Home</a>
            <a href="{% url 'menu' %}">Menu</a>
            <a class="active" href="{% url 'contact' %}">Contact</a>
            <a href="{% url 'team' %}">Our team</a>
        </nav>
    </header>

    <main>
        <section class="page-banner">
            <p class="eyebrow">WE WOULD LOVE TO HEAR FROM YOU</p>
            <h1>Contact Us</h1>
            <p>Have a question? Get in touch with our team.</p>
        </section>

        <section class="section contact-layout">
            <div class="contact-details">
                <h2>Visit Royal Breeze</h2>
                <p><strong>Address</strong><br>Chennai, Tamil Nadu, India</p>
                <p><strong>Phone</strong><br>+91 98765 43210</p>
                <p><strong>Email</strong><br>hello@royalbreeze.example</p>
                <p class="small-note">Replace these sample details with your restaurant's actual contact information.</p>
            </div>

            <form class="contact-form" method="post">
                {% csrf_token %}
                <h2>Send a message</h2>
                {% if messages %}
                    {% for message in messages %}
                        <p class="form-success" role="status">{{ message }}</p>
                    {% endfor %}
                {% endif %}

                <label for="{{ form.name.id_for_label }}">Your name</label>
                {{ form.name }}
                {% for error in form.name.errors %}<p class="form-error">{{ error }}</p>{% endfor %}

                <label for="{{ form.email.id_for_label }}">Email address</label>
                {{ form.email }}
                {% for error in form.email.errors %}<p class="form-error">{{ error }}</p>{% endfor %}

                <label for="{{ form.message.id_for_label }}">Message</label>
                {{ form.message }}
                {% for error in form.message.errors %}<p class="form-error">{{ error }}</p>{% endfor %}

                <button class="btn" type="submit">Send message</button>
            </form>
        </section>
    </main>

    <footer>
        <p>© 2026 Royal Breeze Restaurant. Student project website.</p>
    </footer>
</body>
</html>

admin.html
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Royal Breeze | Our Team</title>
    <link rel="stylesheet" href="{% static 'myapp/style.css' %}">
   
</head>
<body>
    
    <header class="site-header">
        <a class="logo" href="{% url 'royalbreeze' %}">ROYAL <span>BREEZE</span></a>
        <nav>
            <a href="{% url 'royalbreeze' %}">Home</a>
            <a href="{% url 'menu' %}">Menu</a>
            <a href="{% url 'contact' %}">Contact</a>
            <a class="active" href="{% url 'team' %}">Our team</a>
        </nav>
    </header>

    <main>
        <section class="page-banner">
            <p class="eyebrow">MEET THE PEOPLE</p>
            <h1>Our Team & Guests</h1>
            <p>The people connected with Royal Breeze.</p>
        </section>

        <section class="section">
            <h2 class="center">Management team</h2>
            <div class="people-grid">
                <article class="person-card">
                    <img src="{% static 'myapp/ceo.jpeg' %}" alt="CEO portrait">

                    <div>
                        <h3>Your CEO Name</h3>
                        <p>Chief Executive Officer</p>
                    </div>
                </article>
                <article class="person-card">
                    <img src="{% static 'myapp/manager.jpg' %}" alt="Manager portrait">
                    <div>
                        <h3>Your Manager Name</h3>
                        <p>Restaurant Manager</p>
                    </div>
                </article>
                <article class="person-card">
                    <img src="{% static 'myapp/chef.jpg' %}" alt="Head chef portrait">
                    <div>
                        <h3>Your Chef Name</h3>
                        <p>Head Chef</p>
                    </div>
                </article>
            </div>

            <h2 class="center guest-heading">Celebrity guests</h2>
            <div class="people-grid guest-grid">
                <article class="person-card">
                    <img src="{% static 'myapp/vijay.jpg' %}" alt="Actor Vijay">
                    <div>
                        <h3>Vijay</h3>
                        <p>Special Celebrity Guest</p>
                    </div>
                </article>
                <article class="person-card">
                    <img src="{% static 'myapp/jon-snow.jpg' %}" alt="Kit Harington as Jon Snow">
                    <div>
                        <h3>Jon Snow</h3>
                        <p>Special Guest Character</p>
                    </div>
                </article>
            </div>

            <p class="small-note">This is a sample admin information page for the project, not a secure admin login system.</p>
        </section>
    </main>

    <footer>
        <p>© 2026 Royal Breeze Restaurant. Student project website.</p>
    </footer>
</body>
</html>

menu.html
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Royal Breeze | Menu</title>
    <link rel="stylesheet" href="{% static 'myapp/style.css' %}">
</head>
<body>
    <header class="site-header">
        <a class="logo" href="{% url 'royalbreeze' %}">ROYAL <span>BREEZE</span></a>
        <nav>
            <a href="{% url 'royalbreeze' %}">Home</a>
            <a class="active" href="{% url 'menu' %}">Menu</a>
            <a href="{% url 'contact' %}">Contact</a>
            <a href="{% url 'team' %}">Our team</a>
        </nav>
    </header>

    <main>
        <section class="page-banner">
            <p class="eyebrow">MADE FRESH FOR YOU</p>
            <h1>Our Menu</h1>
            <p>Simple favourites, prepared with care.</p>
        </section>

        <section class="section">
            <h2 class="menu-heading">Main course</h2>
            <div class="food-grid">
                <article class="food-card">
                    <img src="{% static 'myapp/biryani.jpg' %}" alt="Chicken biryani">
                    <div class="card-info">
                        <h3>Chicken Biryani</h3>
                        <p>Spiced rice served with raita</p>
                        <strong>₹220</strong>
                    </div>
                </article>
                <article class="food-card">
                    <img src="{% static 'myapp/dosa.jpg' %}" alt="Masala dosa">
                    <div class="card-info">
                        <h3>Masala Dosa</h3>
                        <p>Crispy dosa with potato filling</p>
                        <strong>₹100</strong>
                    </div>
                </article>
                <article class="food-card">
                    <img src="{% static 'myapp/paneer.jpg' %}" alt="Paneer curry">
                    <div class="card-info">
                        <h3>Paneer Butter Masala</h3>
                        <p>Paneer in a creamy tomato gravy</p>
                        <strong>₹180</strong>
                    </div>
                </article>
            </div>

            <h2 class="menu-heading">Desserts & drinks</h2>
            <div class="food-grid">
                <article class="food-card">
                    <img src="{% static 'myapp/dessert .jpg' %}" alt="Chocolate dessert">
                    <div class="card-info">
                        <h3>Chocolate Dessert</h3>
                        <p>A sweet finish to your meal</p>
                        <strong>₹120</strong>
                    </div>
                </article>
                <article class="food-card">
                    <img src="{% static 'myapp/juice.jpg' %}" alt="Fresh juice">
                    <div class="card-info">
                        <h3>Fresh Juice</h3>
                        <p>Seasonal fruit juice</p>
                        <strong>₹80</strong>
                    </div>
                </article>
                <article class="food-card">
                    <img src="{% static 'myapp/icecream.jpg' %}" alt="Ice cream">
                    <div class="card-info">
                        <h3>Ice Cream</h3>
                        <p>Ask for today's flavours</p>
                        <strong>₹90</strong>
                    </div>
                </article>
            </div>

            <p class="small-note">Note: These menu items and prices are sample details for the college project.</p>
        </section>
    </main>

    <footer>
        <p>© 2026 Royal Breeze Restaurant. Student project website.</p>
    </footer>
</body>
</html>


style.css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    color: #30271f;
    background-color: #fffdf8;
    line-height: 1.6;
    padding-bottom: 60px;
}

.site-header {
    position: sticky;
    top: 0;
    z-index: 1000;
    background-color: #fffdf8;
    padding: 20px 7%;
    border-bottom: 1px solid #e9e0d3;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    color: #33251b;
    text-decoration: none;
    font-size: 22px;
    font-weight: bold;
}

.logo span {
    color: #a77a3c;
}

nav a {
    color: #514438;
    text-decoration: none;
    margin-left: 20px;
}

nav a:hover,
nav a.active {
    color: #a77a3c;
}


.hero {
    background-image: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)), url("restaurant.jpg");
    background-size: cover;
    background-position: center;
    color: white;
    padding: 100px 9%;
}

.hero-content {
    max-width: 500px;
}

.eyebrow {
    color: #a77a3c;
    font-size: 13px;
    font-weight: bold;
    margin-bottom: 10px;
}

.hero .eyebrow {
    color: #e6c28d;
}

.hero h1 {
    font-family: Georgia, serif;
    font-size: 48px;
    line-height: 1.2;
    margin-bottom: 15px;
}

.hero h1 span {
    color: #e6c28d;
}

.hero-content p {
    margin-bottom: 20px;
}

.btn {
    display: inline-block;
    background-color: #a77a3c;
    color: white;
    padding: 10px 20px;
    border: none;
    text-decoration: none;
    cursor: pointer;
}

.btn:hover {
    background-color: #805b2b;
}

/* Common sections */
.section {
    padding: 50px 8%;
}

h2 {
    font-family: Georgia, serif;
    font-size: 28px;
    font-weight: normal;
    margin-bottom: 15px;
}

.center {
    text-align: center;
}

.about {
    display: flex;
    align-items: center;
    gap: 35px;
}

.about div,
.about img {
    width: 50%;
}

.about p {
    margin-bottom: 12px;
}

.about-image {
    height: 280px;
    object-fit: cover;
}

.soft-bg,
.page-banner {
    background-color: #f5f0e7;
}

.page-banner {
    text-align: center;
    padding: 45px 20px;
}

.page-banner h1 {
    font-family: Georgia, serif;
    font-size: 38px;
    font-weight: normal;
}

/* Food cards */
.food-grid {
    display: flex;
    gap: 20px;
    margin-top: 25px;
}

.food-card {
    background-color: white;
    border: 1px solid #e9e0d3;
    width: 33.33%;
}

.food-card img {
    width: 100%;
    height: 180px;
    object-fit: cover;
}

.card-info {
    padding: 15px;
}

.card-info h3 {
    font-size: 17px;
}

.card-info p {
    color: #776b60;
    font-size: 14px;
    margin-bottom: 8px;
}

.card-info strong {
    color: #9a6d32;
}

.text-link {
    color: #8d642f;
    text-decoration: none;
    display: inline-block;
    margin-top: 20px;
}

.menu-heading {
    margin-top: 35px;
    border-bottom: 1px solid #e4d9ca;
    padding-bottom: 8px;
}


.contact-layout {
    display: flex;
    gap: 40px;
}

.contact-details,
.contact-form {
    width: 50%;
}

.contact-details p {
    margin: 18px 0;
}

.contact-form {
    background-color: #f5f0e7;
    padding: 25px;
}

.contact-form label {
    display: block;
    margin-top: 12px;
}

.contact-form input,
.contact-form textarea {
    width: 100%;
    padding: 10px;
    margin-top: 5px;
    border: 1px solid #d8cbbb;
    font-family: Arial, sans-serif;
}

.contact-form .btn {
    margin-top: 15px;
}

.form-success {
    color: #25643a;
    margin-bottom: 12px;
}

.form-error {
    color: #a12622;
    font-size: 13px;
    margin-top: 4px;
}


.people-grid {
    display: flex;
    gap: 20px;
    margin-top: 25px;
}

.person-card {
    background-color: white;
    border: 1px solid #e9e0d3;
    width: 33.33%;
}

.person-card img {
    width: 100%;
    height: 250px;
    object-fit: cover;
}

.person-card div {
    padding: 15px;
}

.person-card h3 {
    font-size: 17px;
}

.person-card p {
    color: #776b60;
    font-size: 14px;
}

.guest-heading {
    margin-top: 45px;
}

.guest-grid {
    width: 70%;
    margin-left: auto;
    margin-right: auto;
}

.small-note {
    color: #81776d;
    font-size: 12px;
    margin-top: 18px;
}


footer {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    z-index: 1000;
    background-color: #30271f;
    color: #d8cbbb;
    text-align: center;
    padding: 20px;
    font-size: 13px;
}


@media screen and (max-width: 700px) {
    .site-header {
        flex-direction: column;
        gap: 15px;
    }

    nav a {
        margin: 0 8px;
    }

    .about,
    .contact-layout,
    .food-grid,
    .people-grid {
        flex-direction: column;
    }

    .about div,
    .about img,
    .contact-details,
    .contact-form,
    .food-card,
    .person-card,
    .guest-grid {
        width: 100%;
    }

    .hero {
        padding: 70px 8%;
    }

    .hero h1 {
        font-size: 38px;
    }
}



```


## OUTPUT:
![alt text](<Screenshot (47).png>)
![alt text](<Screenshot (48).png>)
![alt text](<Screenshot (49).png>)
![alt text](<Screenshot (50).png>)

## RESULT:
The program for designing software company website using HTML and CSS is completed successfully.

## Run the website locally

From the project root, install Django and start the application:

```powershell
python -m pip install -r requirements.txt
Set-Location viknesh
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. The menu, contact form, and team page are available from the site navigation. Contact form submissions are saved and can be reviewed in the Django admin at `/admin/`.
