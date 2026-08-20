import duckdb
import reflex as rx

class AnalyticsEngine(rx.State):
    """
    DuckDB-powered analytics engine.
    Embedded directly in the Python process for zero-latency OLAP queries.
    Ideal for querying massive Parquet datasets of listen history.
    """
    total_plays: int = 0

    def init_db(self):
        # In a real scenario, this connects to a local duckdb file or memory
        # and creates the schema. We'll use memory for this scaffold.
        conn = duckdb.connect(database=':memory:')
        conn.execute("CREATE TABLE IF NOT EXISTS streams (track_id VARCHAR, timestamp TIMESTAMP)")
        
    def log_play(self, track_id: str):
        # Fast insert into DuckDB
        conn = duckdb.connect(database=':memory:')
        conn.execute(f"INSERT INTO streams VALUES ('{track_id}', current_timestamp)")
        self.calculate_stats()

    def calculate_stats(self):
        conn = duckdb.connect(database=':memory:')
        # Complex aggregations happen instantly
        result = conn.execute("SELECT COUNT(*) FROM streams").fetchone()
        if result:
            self.total_plays = result[0]
