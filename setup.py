from setuptools import setup, find_packages

setup(
    name="prayer-times-location",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "requests",
        "geocoder",
    ],
    entry_points={
        "console_scripts": [
            "prayer-times=prayer_times_lib.cli:main",
        ],
    },
    author="AljokerAlmsri",
    description="A Python library to fetch prayer times based on current user location.",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/AljokerAlmsri/prayer-times-location",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
