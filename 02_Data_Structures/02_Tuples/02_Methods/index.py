# ==========================================
# METHOD: .index()
# ==========================================

# Definition: Searches the tuple for a specified value and returns its position.
# Note: If there are multiple occurrences, it returns the index of the FIRST one.
# If the value is not found, it raises a ValueError.

print("--- FINDING THE INDEX IN A TUPLE ---")

# Scenario: A predefined list of database servers in order of priority
db_servers = ("db_primary", "db_replica_1", "db_replica_2", "db_analytics")
print(f"Database Routing: {db_servers}")
# Output: Database Routing: ('db_primary', 'db_replica_1', 'db_replica_2', 'db_analytics')

# Finding the exact position to route a read-only query
replica_position = db_servers.index("db_replica_1")

print(f"'db_replica_1' is located at index: {replica_position}")
# Output: 'db_replica_1' is located at index: 1