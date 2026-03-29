from setuptools import setup

setup(
    name="haas-ai",
    version="0.1.0",
    description="Hallucination as a Service. Controlled synthetic data with intentional errors.",
    py_modules=["haas"],
    python_requires=">=3.8",
    install_requires=[],
    extras_require={"server": ["fastapi>=0.100.0", "uvicorn>=0.20.0"]},
    entry_points={"console_scripts": ["haas=haas:main"]},
    author="ShipItAndPray",
    license="MIT",
    keywords=["synthetic-data", "testing", "red-team", "adversarial", "hallucination", "ai-safety"],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Software Development :: Testing",
    ],
    url="https://github.com/ShipItAndPray/haas",
)
