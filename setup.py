from setuptools import setup, find_packages
import os

# Read the contents of README.md
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="denguedata",
    version="0.1.0",
    author="Renzo Enrique Diaz Bautista",
    description=(
        "A curated collection of dengue datasets for data analysis, "
        "statistical modeling, and epidemiological research. "
        "Includes bangladesh_dengue (survey dataset on dengue fever prevalence "
        "and clinical characteristics in the Dhaka region) and "
        "philippines_dengue (regional dataset on recorded dengue cases and "
        "deaths in the Philippines, 2016-2020)."
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/renZyntax/denguedata",
    project_urls={
        "Bug Tracker": "https://github.com/renZyntax/denguedata/issues",
        "Documentation": "https://github.com/renZyntax/denguedata",
        "Source Code": "https://github.com/renZyntax/denguedata",
    },
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "denguedata": [
            "data/*.csv",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",

        # Audience
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",

        # License
        "License :: OSI Approved :: MIT License",

        # Topics
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Software Development :: Libraries :: Python Modules",

        # Python Versions
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",

        # OS
        "Operating System :: OS Independent",

        # Language
        "Natural Language :: English",
    ],
    keywords=[
        "datasets", "dengue", "dengue fever", "epidemiology",
        "public health", "Bangladesh", "Dhaka", "Philippines",
        "spatiotemporal analysis", "data science", "statistics",
        "machine learning", "research", "open science", "open data",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pandas>=1.5",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
        "docs": [
            "mkdocs",
            "mkdocs-material",
        ],
    },
    license="MIT",
    zip_safe=False,
)