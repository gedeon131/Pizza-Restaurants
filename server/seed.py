from app import app
from models import db, Restaurant, Pizza, RestaurantPizza

with app.app_context():
    
    # Delete all rows in tables
    RestaurantPizza.query.delete()
    Restaurant.query.delete()
    Pizza.query.delete()
    db.session.commit()

    print("Creating restaurants...")
    # Create restaurants
    shack = Restaurant(name="Karen's Pizza Shack", address="address1")
    bistro = Restaurant(name="Sanjay's Pizza", address="address2") 
    palace = Restaurant(name="Kiki's Pizza", address="address3")
    
    db.session.add_all([shack, bistro, palace])
    db.session.commit()

    print("Creating pizzas...")
    # Create pizzas  
    cheese = Pizza(name="Emma", ingredients="Dough, Tomato Sauce, Cheese")
    pepperoni = Pizza(name="Geri", ingredients="Dough, Tomato Sauce, Cheese, Pepperoni")
    california = Pizza(name="Melanie", ingredients="Dough, Sauce, Ricotta, Red peppers, Mustard")
    
    db.session.add_all([cheese, pepperoni, california])
    db.session.commit()

    print("Creating restaurant pizzas...")
    # Create restaurant_pizzas - utilisez les objets directement
    rp1 = RestaurantPizza(price=1)
    rp1.restaurant = shack
    rp1.pizza = cheese
    
    rp2 = RestaurantPizza(price=2) 
    rp2.restaurant = shack
    rp2.pizza = pepperoni
    
    rp3 = RestaurantPizza(price=3)
    rp3.restaurant = bistro  
    rp3.pizza = california
    
    rp4 = RestaurantPizza(price=4)
    rp4.restaurant = palace
    rp4.pizza = cheese
    
    db.session.add_all([rp1, rp2, rp3, rp4])
    db.session.commit()
    
    print("Seed data created successfully!")