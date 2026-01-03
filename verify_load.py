import sys
import os

try:
    from agent import root_agent
    print(f"Successfully imported agent: {root_agent.name}")
except Exception as e:
    print(f"Failed to import agent: {e}")
    import traceback
    traceback.print_exc()
