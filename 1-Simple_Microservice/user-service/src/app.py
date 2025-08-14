from flask import Flask, request, jsonify
from models import Base, User
from database import engine, SessionLocal

app = Flask(__name__)
Base.metadata.create_all(bind=engine)


@app.route("/users", methods=["GET"])
def get_users():
    db = SessionLocal()
    users = db.query(User).all()
    db.close()
    return jsonify([{"id": u.id, "name": u.name} for u in users])


@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    db = SessionLocal()
    new_user = User(name=data["name"])
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    db.close()
    return jsonify({"id": new_user.id, "name": new_user.name}), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
