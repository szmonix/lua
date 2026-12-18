import subprocess
from pathlib import Path
script = Path(__file__).resolve().parent.parent / "script.lua"
#Path(__file__).resolve() - path of this script
#.parent.parent / - going up two directories
# "script.lua" - name of the script to run

subprocess.run(["lua", str(script)], check=True) 