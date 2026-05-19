import subprocess
import shutil
import os

def run_ani_cli():
    bash_path = shutil.which("bash")

    if not bash_path:
        user_home = os.path.expanduser("~")
        scoop_path = os.path.join(user_home, "scoop", "apps", "git", "current", "bin", "bash.exe")
        
        if os.path.exists(scoop_path):
            bash_path = scoop_path

    if not bash_path:
        print("Error: Could not find 'bash.exe'.")
        print("Please restart VS Code to refresh your Path, or verify Scoop installed Git.")
        return

    print(f"Found Bash at: {bash_path}")

    try:
        print("Checking for updates (ani-cli -U)...")
        subprocess.run([bash_path, "-c", "ani-cli -U"])
        print("Starting ani-cli...")
        subprocess.run([bash_path, "-c", "ani-cli"])
        
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_ani_cli()