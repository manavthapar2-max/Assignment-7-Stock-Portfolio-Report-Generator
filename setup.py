from setuptools import setup


setup(
    name="portfolio_report",
    version="1.0.0",
    description="Stock Portfolio Performance Report Generator",
    py_modules=["portfolio", "report"],
    install_requires=["requests"],
    entry_points={
        "console_scripts": [
            "portfolio_report=report:main",
        ],
    },
)