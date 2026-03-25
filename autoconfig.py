from validator import check_password, check_email

class BaseConfig:
    #add something

    def __init__(self, path, check_unique=True):
        self.path = path

class CustomConfig(BaseConfig):
    def __init__(self, path, password=None, email=None, check_unique=False):
        super().__init__(path, check_unique)
        if password is not None:
            self.password = password
            if check_unique:
                check_password(password)
        if email is not None:
            self.email = email
            if check_unique:
                check_email(email)