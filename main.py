
import sqlite3

banco = sqlite3.connect("empresa.db")

cursor = banco.cursor()

# cursor.execute("CREATE TABLE pessoas (nome text,idade integer, email text)")

# cursor.execute("INSERT INTO pessoas VALUES('MARCOS',30,'MARCOS@gmail.com')")


banco.commit()

# cursor.execute ("SELECT nome,salario FROM funcionarios ")
# cursor.execute("SELECT * FROM funcionarios WHERE nome = 'Carla'")
cursor.execute("SELECT nome, cargo,departamento FROM funcionarios WHERE departamento = 'TI' ")

print(cursor.fetchall())