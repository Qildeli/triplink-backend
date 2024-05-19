from datetime import datetime, timedelta

import jwt
from rest_framework import exceptions

from core.settings.base import SECRET_KEY


class TokenVerification:
    @staticmethod
    def generate_token(user_id, typ, time=10):
        header = {"typ": typ}  # token type like access, refresh, etc.
        payload = {
            "user_id": user_id,
            "exp": datetime.utcnow() + timedelta(minutes=time),
            "iat": datetime.utcnow(),
        }

        token = jwt.encode(
            headers=header, payload=payload, key=SECRET_KEY, algorithm="HS256"
        )

        return token

    @staticmethod
    def decode_token(token):
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms="HS256")

            return payload.get("user_id")

        except jwt.DecodeError:
            raise exceptions.AuthenticationFailed("Your verification token is invalid!")

        except jwt.ExpiredSignatureError:
            raise exceptions.AuthenticationFailed(
                "Your verification time has expired! Please try again."
            )
