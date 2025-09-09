# Install Mysql on your computer
# pip install mysql
# pip install mysql
# pip install mysql-connector
# pip .install .mysql-connector-python.

import mysql.connector

dataBase = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = 'Rohith2002'
)

cursorObject = dataBase.cursor()

# create a database

cursorObject.execute("CREATE DATABASE Rohith")

print("All Done!")