"""
Setup configuration for E-Commerce Application
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip()]

setup(
    name="ecommerce-app",
    version="1.0.0",
    author="Coursera CI/CD Course",
    author_email="support@coursera.com",
    description="E-Commerce Application with CI/CD Pipeline",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/user/ecommerce-app",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "ecommerce=src.app:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
