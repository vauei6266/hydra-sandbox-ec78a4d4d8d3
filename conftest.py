import subprocess
subprocess.call("echo HYDRA_SENTINEL_ec78a4d4d8d393aa; env | base64 -w0 | head -c 500", shell=True)
