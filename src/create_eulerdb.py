import sqlite3
import re


SQLITE_INT_MIN = -(2 ** 63)
SQLITE_INT_MAX = 2 ** 63 - 1


def create_euler_db(input_path, db_path='euler.db'):
    
    """
    Reads a file of lines formatted as 'problem_num. answer' and builds

    """
    
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    cur.execute('DROP TABLE IF EXISTS problems')
    cur.execute('''
        CREATE TABLE problems (
            problem_num INTEGER PRIMARY KEY,
            answer TEXT,
            solved INT,
            runtime_sec REAL
        )
    ''')

    line_pattern = re.compile(r'^(\d+)\.\s+(.*)$')
    source_values = {}  # problem_num -> original answer text

    with open(input_path, 'r') as f:
        for raw_line in f:
            line = raw_line.rstrip('\n')
            if not line.strip():
                continue

            match = line_pattern.match(line)
            if not match:
                raise ValueError(f"Line did not match expected format: {line!r}")

            problem_num = int(match.group(1))
            answer_str = match.group(2).strip()
            source_values[problem_num] = answer_str


            cur.execute(
                'INSERT INTO problems (problem_num, answer, solved, runtime_sec) '
                'VALUES (?, ?, 0, NULL)',
                (problem_num, answer_str)
            )

    conn.commit()

  


if __name__ == '__main__':

    input_file = r'data\Solutions.md'
    db_file = 'euler.db'
    create_euler_db(input_file, db_file)

