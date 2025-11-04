from flask import Flask, request, make_response, jsonify
from flask_migrate import Migrate
from flask_restful import Api, Resource

from models import db, Restaurant, Pizza, RestaurantPizza

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

migrate = Migrate(app, db)
db.init_app(app)
api = Api(app)

@app.route('/')
def index():
    return '<h1>Code challenge</h1>'

# GET /restaurants
class Restaurants(Resource):
    def get(self):
        restaurants = Restaurant.query.all()
        # Format demandé: seulement id, name, address
        restaurants_data = [
            {
                "id": restaurant.id,
                "name": restaurant.name, 
                "address": restaurant.address
            }
            for restaurant in restaurants
        ]
        return make_response(restaurants_data, 200)

api.add_resource(Restaurants, '/restaurants')

# GET /restaurants/<int:id> et DELETE /restaurants/<int:id>
class RestaurantByID(Resource):
    def get(self, id):
        restaurant = Restaurant.query.filter_by(id=id).first()
        if not restaurant:
            return make_response({"error": "Restaurant not found"}, 404)
        
        # Format demandé avec restaurant_pizzas incluant les pizzas
        restaurant_data = restaurant.to_dict()
        return make_response(restaurant_data, 200)

    def delete(self, id):
        restaurant = Restaurant.query.filter_by(id=id).first()
        if not restaurant:
            return make_response({"error": "Restaurant not found"}, 404)
        
        db.session.delete(restaurant)
        db.session.commit()
        return make_response('', 204)

api.add_resource(RestaurantByID, '/restaurants/<int:id>')

# GET /pizzas
class Pizzas(Resource):
    def get(self):
        pizzas = Pizza.query.all()
        # Format demandé: seulement id, name, ingredients
        pizzas_data = [
            {
                "id": pizza.id,
                "name": pizza.name,
                "ingredients": pizza.ingredients
            }
            for pizza in pizzas
        ]
        return make_response(pizzas_data, 200)

api.add_resource(Pizzas, '/pizzas')

# POST /restaurant_pizzas
class RestaurantPizzas(Resource):
    def post(self):
        data = request.get_json()
        
        try:
            # Validation du prix
            price = data.get('price')
            if not 1 <= price <= 30:
                return make_response({"errors": ["validation errors"]}, 400)
            
            restaurant_pizza = RestaurantPizza(
                price=price,
                pizza_id=data['pizza_id'],
                restaurant_id=data['restaurant_id']
            )
            
            db.session.add(restaurant_pizza)
            db.session.commit()
            
            # Retourner les données avec les relations comme demandé
            return make_response(restaurant_pizza.to_dict(), 201)
            
        except Exception as e:
            db.session.rollback()
            return make_response({"errors": ["validation errors"]}, 400)

api.add_resource(RestaurantPizzas, '/restaurant_pizzas')

if __name__ == '__main__':
    app.run(port=5555, debug=True)