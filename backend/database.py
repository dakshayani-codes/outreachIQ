import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_connection():
    """Get a database connection"""
    conn = psycopg2.connect(DATABASE_URL)
    return conn

def get_cursor(conn):
    """Get cursor that returns results as dicts"""
    return conn.cursor(cursor_factory=RealDictCursor)