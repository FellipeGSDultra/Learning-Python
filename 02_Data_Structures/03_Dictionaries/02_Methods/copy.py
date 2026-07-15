# ==========================================
# METHOD: .copy()
# ==========================================

# Definition: Returns a copy of the dictionary.

print("--- COPYING A DICTIONARY ---")

# Scenario: Modifying a temporary system configuration without altering the default one
default_config = {"debug_mode": False, "max_connections": 100}

# Creating a safe copy to test a new setup
test_config = default_config.copy()
test_config["debug_mode"] = True

print(f"Default Config (Safe & Unchanged): {default_config}")
# Output: Default Config (Safe & Unchanged): {'debug_mode': False, 'max_connections': 100}

print(f"Test Config (Modified): {test_config}")
# Output: Test Config (Modified): {'debug_mode': True, 'max_connections': 100}