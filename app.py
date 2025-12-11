from flask import *
from flask_restful import *
import uuid

app = Flask(__name__)
api = Api(app)
users={}


class RegisterUser(Resource):
    '''Post Method to register a user'''
    def post(self):
        # 1. Get JSON body
        data = request.get_json()
        
        # Check if body is missing
        if data is None:
            return {"error": "Request body must be JSON"}, 400
        
        # 2. Extract required fields
        name = data.get("name")
        age = data.get("age")
        
        # Check fields
        if name is None or age is None:
            return {"error": "'name' and 'age' are required"}, 400
        
        # 3. Validate age is number
        if isinstance(age,int):
            age_int = age
        else:
            try:
                age_int = int(age)
            except (ValueError,TypeError):
                return {"error": "'age' must be a number"}, 400
        
        # 4. Generate UUID for user
        user_id = str(uuid.uuid4())

        # 5. Create User Object
        user={
            "id":user_id,
            "name":name,
            "age":age_int,
            "runs": []
        }
        
        # 6. Save user in memory
        users[user_id]=user
        
        # 7. Return response
        return user, 200


class UserResource(Resource):
    def get(self,user_id):
        if user_id not in users:
            return{"error": "User not found"},404
        
        return users[user_id],200

    def delete(self,user_id):
        if user_id not in users:
            return {"error":"User not found"},404
        
        del users[user_id]
        
        return {},200

class ListUsers(Resource):
    def get(self):
        return {"users":list(users.values())},200

class RunResource(Resource):
    def put(self,user_id):
        if user_id not in users:
            return {"error": "User not found"},404

        data = request.get_json()
        if data is None:
            return {"error":"Request body must be JSON"},400
        
        date = data.get("date")
        time = data.get("time")
        distance = data.get("distance")
        
        if date is None or time is None or distance is None:
            return {"error": "'date', 'time', and 'distance' are required"}, 400
        
        run = {
            "date": date,
            "time": time,
            "distance": distance
        }
        
        users[user_id]["runs"].append(run)
        
        return run, 200
    
    def get(self,user_id):
        if user_id not in users:
            return {"error": "User not found"},404
        
        return {"runs": users[user_id]["runs"]},200


class HealthCheck(Resource):
    def get(self):
        return {"status": "ok"}, 200


api.add_resource(HealthCheck, "/health")
api.add_resource(RegisterUser, "/user")
api.add_resource(ListUsers, "/users")
api.add_resource(UserResource, "/user/<string:user_id>")
api.add_resource(RunResource, "/runs/<string:user_id>")


if __name__ == "__main__":
    app.run(debug=True)
