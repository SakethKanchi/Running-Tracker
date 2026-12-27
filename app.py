import uuid

from flask import Flask, request
from flask_restful import Api, Resource

app = Flask(__name__)
api = Api(app)
users = {}


class RegisterUser(Resource):
    def post(self):
        data = request.get_json()
        if data is None:
            return {"error": "Request body must be JSON"}, 400

        name = data.get("name")
        age = data.get("age")
        if name is None or age is None:
            return {"error": "'name' and 'age' are required"}, 400

        try:
            # Keep JSON booleans unchanged, like other integer instances.
            age = age if isinstance(age, int) else int(age)
        except (ValueError, TypeError):
            return {"error": "'age' must be a number"}, 400

        user_id = str(uuid.uuid4())
        user = {"id": user_id, "name": name, "age": age, "runs": []}
        users[user_id] = user
        return user, 200


class UserResource(Resource):
    def get(self, user_id):
        user = users.get(user_id)
        if user is None:
            return {"error": "User not found"}, 404
        return user, 200

    def delete(self, user_id):
        if users.pop(user_id, None) is None:
            return {"error": "User not found"}, 404
        return {}, 200

class ListUsers(Resource):
    def get(self):
        return {"users": list(users.values())}, 200

class RunResource(Resource):
    def put(self, user_id):
        user = users.get(user_id)
        if user is None:
            return {"error": "User not found"}, 404

        data = request.get_json()
        if data is None:
            return {"error": "Request body must be JSON"}, 400

        run = {field: data.get(field) for field in ("date", "time", "distance")}
        if None in run.values():
            return {"error": "'date', 'time', and 'distance' are required"}, 400

        user["runs"].append(run)
        return run, 200

    def get(self, user_id):
        user = users.get(user_id)
        if user is None:
            return {"error": "User not found"}, 404
        return {"runs": user["runs"]}, 200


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
