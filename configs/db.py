import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

db = mysql.connector.connect(
    host=os.getenv("APP_DB_HOST"),
    user=os.getenv("APP_DB_ADMIN"),
    password=os.getenv("APP_DB_PASSWORD"),
    database=os.getenv("APP_DB_NAME")
)

cursor = db.cursor(dictionary=True)