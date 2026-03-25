from autoconfig import CustomConfig

"""
my_config = CustomConfig(path="../config.json", email="", password="", database_url="", debug=True...)
...
DATABASE_URL = my_config.database_url
"""

if __name__ == '__main__':
    my_config = CustomConfig(path="../config.json", email="1234@", check_unique=True)