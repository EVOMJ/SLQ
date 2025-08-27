
import sqlite3

banco = sqlite3.connect("escola.db")

cursor = banco.cursor()

# cursor.execute("CREATE TABLE pessoas (nome text,idade integer, email text)")

# cursor.execute("INSERT INTO pessoas VALUES('MARCOS',30,'MARCOS@gmail.com')")


banco.commit()
# cursor.execute("SELECT * FROM alunos")

cursor.execute ("SELECT alunos,FROM WHERE  id = "3"  ")
# cursor.execute("SELECT * FROM funcionarios WHERE nome = 'Carla'")

print(cursor.fetchall())