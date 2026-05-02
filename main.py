from analyzer import LogAnalyzer
from database import connection, cursor
import matplotlib.pyplot as plt

file_path = "logs/system.log"

analyzer = LogAnalyzer(file_path)

analyzer.load_logs()

levels = analyzer.count_levels()

errors = analyzer.find_errors()

print("📊 Resumo:", levels)

print("\\n❌ Erros:")

for error in errors:
    print(error)

# salvar no banco

for log in analyzer.logs:

    parts = log.split(" ", 3)

    log_date = parts[0] + " " + parts[1]

    level = parts[2]

    message = parts[3]

    sql = """
    INSERT INTO logs
    (log_date, log_level, message)
    VALUES (%s, %s, %s)
    """

    values = (log_date, level, message)

    cursor.execute(sql, values)

connection.commit()

print("\\n✅ Logs salvos no MySQL!")

# gráfico

plt.bar(levels.keys(), levels.values())

plt.title("Logs por nível")

plt.savefig("charts/errors.png")

plt.show()

# relatório

with open("reports/report.txt", "w") as file:

    file.write("RELATÓRIO DE LOGS\\n\\n")

    file.write(str(levels))

    file.write("\\n\\nERROS:\\n")

    for error in errors:
        file.write(error)