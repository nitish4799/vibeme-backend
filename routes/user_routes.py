from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from bson.json_util import dumps
from bson import json_util
import json
from bson import ObjectId
from fastapi import Path
from pymongo import ReturnDocument, UpdateOne


from utils.password import hash_password, verify_password
from core.auth import create_access_token, decode_token
from core.config import users_collection
from models.user_model import User, AddFriend

router = APIRouter()


@router.get("/users")
def get_users():
    users_cursor = users_collection.find({})
    users_json = json.loads(dumps(users_cursor))
    return JSONResponse(content=users_json)


@router.get("/users/{token}")
def get_user(token: str = Path(...)):
    try:
        print(f"Received token: {token}")
        userid = decode_token(token)
        print(f"Decoded user ID: {userid}")
        user = users_collection.find_one({"_id": ObjectId(userid)})
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        user_json = json.loads(dumps(user))
        return JSONResponse(content=user_json)
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=400, detail="Invalid token or user ID format")


@router.post("/signup")
def create_user(user: User):
    # Check for existing user by email or phone
    if user.email and users_collection.find_one({"email": user.email}):
        raise HTTPException(
            status_code=400, detail="User with this email already exists"
        )
    if user.phone_number and users_collection.find_one(
        {"phone_number": user.phone_number}
    ):
        raise HTTPException(
            status_code=400, detail="User with this phone number already exists"
        )

    user_model = user.model_dump()
    user_model["password"] = hash_password(user_model["password"])
    response = users_collection.insert_one(user_model)
    new_user = users_collection.find_one({"_id": response.inserted_id})
    new_user_json = json.loads(dumps(new_user))
    return JSONResponse(content=new_user_json)


@router.post("/login")
def login_user(userDetails: User):
    # Look up user by email or phone
    user = None
    if userDetails.email:
        user = users_collection.find_one({"email": userDetails.email})
    elif userDetails.phone_number:
        user = users_collection.find_one({"phone_number": userDetails.phone_number})

    if not user:
        raise HTTPException(status_code=400, detail="User does not exist.")
    if not verify_password(userDetails.password, user["password"]):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token_data = {"sub": str(user["_id"])}
    token = create_access_token(token_data)
    user_json = json.loads(json_util.dumps(user))
    return {
        "user": user_json,
        "access_token": token,
        "token_type": "bearer",
        "message": "Login Successful.",
    }

@router.post('/addfriend')
async def add_friend(data: AddFriend):
    try:
        # Decode token to get current user ID
        print(data)
        current_user_id = decode_token(data.token)
        current_user = users_collection.find_one({"_id": ObjectId(current_user_id)})
        if not current_user:
            raise HTTPException(status_code=404, detail="User not found (token)")

        # Find friend user by email or username
        friend_user = users_collection.find_one({"email": data.username})
        if not friend_user:
            raise HTTPException(status_code=404, detail="User not found (username)")

        friend_user_id = str(friend_user["_id"])

        # Avoid duplicate additions
        if friend_user_id in current_user.get("friends", []):
            return {"message": "Already friends"}

        # Use $addToSet to prevent duplicates
        operations = [
            UpdateOne(
                {"_id": ObjectId(current_user_id)},
                {"$addToSet": {"friends": friend_user_id}}
            ),
            UpdateOne(
                {"_id": friend_user["_id"]},
                {"$addToSet": {"friends": current_user_id}}
            )
        ]

        users_collection.bulk_write(operations)

        return {"message": "Friendship added successfully"}

    except Exception as e:
        print("Add Friend Error:", e)
        raise HTTPException(status_code=400, detail="Failed to add friend")