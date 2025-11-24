from passlib.context import CryptContext

pwd_cxt = CryptContext(schemes = ["bcrypt"], deprecated = "auto")
MAX_PASSWORD_LENGTH= 72
class Hash():
    def bcrypt(password : str):
        truncated_password = password[:MAX_PASSWORD_LENGTH]
        return pwd_cxt.hash(truncated_password)
    def verify(hashed_password, plain_password):
        return pwd_cxt.verify(plain_password, hashed_password)