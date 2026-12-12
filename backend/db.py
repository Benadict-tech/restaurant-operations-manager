import pymysql
import pymysql.cursors

def get_conn():
    return pymysql.connect(
        host="localhost", user ="deeps",
        password ="deeps123",database = "deeps_cafe",
        cursorclass =pymysql.cursors.DictCursor 
    )