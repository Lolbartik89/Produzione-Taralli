from setuptools import setup, find_packages

setup(
    name='Produzione Taralli',
    version='1.0.0',
    description='Applicazione per la gestione della produzione di taralli',
    author='Vlad',
    python_requires='>=3.7',
    install_requires=[
        'openpyxl>=3.10.0',
    ],
    entry_points={
        'console_scripts': [
            'taralli=main:main',
        ],
    },
    include_package_data=True,
)
