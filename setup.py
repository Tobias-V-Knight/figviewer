from setuptools import setup, find_packages

setup(
    name="figviewer",
    version="1.0.0",
    description="Spyder-style arrow key navigation for Matplotlib plots",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=["matplotlib>=3.0"],
)
