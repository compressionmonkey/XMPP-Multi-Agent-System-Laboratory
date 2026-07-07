"""
Main entry point for running backend SPADE agents.
This script will eventually coordinate the agent lifecycle and connection to ejabberd.
"""
import time
# from coordinator_agent import CoordinatorAgent

def main():
    print("Starting Multi-Agent Simulation Backend...")
    # Initialize and start agents here
    # coordinator = CoordinatorAgent("coordinator@localhost", "password")
    # coordinator.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping agents...")

if __name__ == "__main__":
    main()
