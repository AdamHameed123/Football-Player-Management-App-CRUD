import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

db_name = os.getenv("DB_NAME")
db_user = os.getenv("DB_USER")
db_pw = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")

def getFootballers():
    conn = psycopg2.connect(dbname=db_name, user=db_user, password=db_pw, host=db_host)
    cur = conn.cursor()
    cur.execute('SELECT id, fullname, date_of_birth, position, kit_number, status FROM public."Footballers"')
    footballers = cur.fetchall()
    cur.close()
    conn.close()
    return footballers

def executeQuery(query, values=None):
    conn = psycopg2.connect(dbname=db_name, user=db_user, password=db_pw, host=db_host)
    cur = conn.cursor()
    if values:
        cur.execute(query, values)
    else:
        cur.execute(query)
    conn.commit()
    cur.close()
    conn.close()

def addFootballer(fullname, date_of_birth, position, kit_number, status):
    query = 'INSERT INTO public."Footballers" (fullname, date_of_birth, position, kit_number, status) VALUES (%s, %s, %s, %s, %s)'
    values = (fullname, date_of_birth, position, kit_number, status)
    executeQuery(query, values)

def deleteFootballer(footballer_id):
    query = 'DELETE FROM public."Footballers" WHERE id = %s'
    values = (footballer_id,)
    executeQuery(query, values)

def updateFootballer(footballer_id, fullname, date_of_birth, position, kit_number, status):
    query = 'UPDATE public."Footballers" SET fullname = %s, date_of_birth = %s, position = %s, kit_number = %s, status = %s WHERE id = %s'
    values = (fullname, date_of_birth, position, kit_number, status, footballer_id)
    executeQuery(query, values)