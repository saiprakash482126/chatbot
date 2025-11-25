# import os
# from dotenv import load_dotenv

# load_dotenv()

# class Config:
#  # MySQL Configuration
#     MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')
#     MYSQL_USER = os.getenv('MYSQL_USER', 'root')
#     MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', '')
#     MYSQL_DATABASE = os.getenv('MYSQL_DATABASE', 'company_db')
#     MYSQL_PORT = int(os.getenv('MYSQL_PORT', 3306))
#  # Flask Configuration
#     SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
#     DEBUG = os.getenv('DEBUG', True)




import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # PostgreSQL Configuration
    POSTGRES_HOST = os.getenv('POSTGRES_HOST', 'localhost')
    POSTGRES_USER = os.getenv('POSTGRES_USER', 'postgres')
    POSTGRES_PASSWORD = os.getenv('POSTGRES_PASSWORD', '')
    POSTGRES_DB = os.getenv('POSTGRES_DB', 'company_db')
    POSTGRES_PORT = int(os.getenv('POSTGRES_PORT', 5432))

    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    DEBUG = os.getenv('DEBUG', True)
