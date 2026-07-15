# ==========================================
# METHOD: .count()
# ==========================================

# Definition: Returns the number of times a specified value occurs in a tuple.

print("--- COUNTING OCCURRENCES IN A TUPLE ---")

# Scenario: Analyzing a fixed, read-only log of server connection attempts
connection_logs = ("success", "failed", "success", "success", "timeout", "failed")
print(f"Server Logs: {connection_logs}")
# Output: Server Logs: ('success', 'failed', 'success', 'success', 'timeout', 'failed')

# Counting specific events
successful_attempts = connection_logs.count("success")
failed_attempts = connection_logs.count("failed")

print(f"Successful connections: {successful_attempts}")
# Output: Successful connections: 3

print(f"Failed connections: {failed_attempts}")
# Output: Failed connections: 2