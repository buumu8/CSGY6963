import sys
from pathlib import Path
import pysqlite3
from datetime import datetime, timedelta

if len(sys.argv) != 2:
    print("Error! - No History File Specified!")
    sys.exit(1)

filename = sys.argv[1]
file_path = Path(filename)

if not file_path.is_file():
    print("Error! - File Not Found!")
    sys.exit(1)

print(f"Source File: {file_path}")

try:
    connection = pysqlite3.connect(file_path)
    cursor = connection.cursor()

    # Download Count
    cursor.execute("SELECT count(*) from downloads;")
    download_counts = cursor.fetchone()
    print(f"Total Downloads: {download_counts[0]}")

    # File Name
    # cursor.execute("PRAGMA table_info(downloads)")
    cursor.execute(
        "SELECT target_path from downloads order by end_time - start_time DESC limit 1;"
    )
    target_path = cursor.fetchone()
    file_name = target_path[0].split("\\")[-1]
    print(f"File Name: {file_name}")

    # File Size
    cursor.execute(
        f"SELECT received_bytes from downloads where target_path like '%{file_name}%'"
    )
    file_size = cursor.fetchone()
    print(f"File Size: {file_size[0]}")

    # Unique Search Terms
    cursor.execute("select count(distinct term) from keyword_search_terms;")
    unique_search_term = cursor.fetchone()
    print(f"Unique Search Terms: {unique_search_term[0]}")

    # Most Recent Search
    # cursor.execute(
    #     "select term from keyword_search_terms order by keyword_id ASC limit 1;"
    # )
    cursor.execute(
        "select * from keyword_search_terms as a join urls as b on a.url_id = b.id order by b.last_visit_time DESC limit 1;"
    )
    most_recent_search = cursor.fetchone()
    print(f"Most Recent Search: {most_recent_search[2]}")
    dt = datetime(1601, 1, 1) + timedelta(microseconds=most_recent_search[9])
    print(f"Most Recent Search Date/Time: {dt.strftime('%Y-%b-%d %H:%M:%S')}")
    # rows = cursor.fetchall()
    # for row in rows:
    #     print(row)

    # List tables
    # cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    # tables = cursor.fetchall()
    # print("Tables in database:", tables)

    # List table schema
    # cursor.execute("PRAGMA table_info(downloads);")
    # rows = cursor.fetchall()
    # for row in rows:
    #     print(row)
except pysqlite3.Error as e:
    print(f"An error occurred: {e}")
finally:
    if connection:
        connection.close()
