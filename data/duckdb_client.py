
import duckdb
import os

class DuckDBClient:
    def __init__(self):
        db_path = os.path.join(os.path.dirname(__file__), 'resources', 'cheminventory.db')
        self.con = duckdb.connect(database=db_path, read_only=False)

    def execute_query(self, query):
        """
        Executes a SQL query and returns the result.
        """
        try:
            result = self.con.execute(query).fetchall()
            return {"result": result}
        except Exception as e:
            return {"error": str(e)}

    def close(self):
        self.con.close()
