import pymysql

# Connection details (Apna password yahan likhein)
conn = pymysql.connect(host='localhost', user='root', password='yourpassword')
cursor = conn.cursor()

try:
    cursor.execute("CREATE DATABASE college_cab_db")
    print("Database 'college_cab_db' created successfully!")
except Exception as e:
    print(f"Error: {e}")

conn.close()