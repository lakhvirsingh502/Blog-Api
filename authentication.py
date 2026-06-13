from jose import jwt
secret_key = "123456"
def create_token(id : int):
    data = {
        "user_id" : id

    }
    return jwt.encode(
        data,
        secret_key,
        algorithm="HS256"
    )

def access_token(token):
    return jwt.decode(
        token,
        secret_key,
        algorithms="HS256"
    )