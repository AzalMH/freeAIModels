from setuptools import setup
from Cython.Build import cythonize

setup(ext_modules=cythonize("clientsconf.py", language_level=3))