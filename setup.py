from setuptools import setup, find_packages
setup(name='crypto-price-alert', version='1.0.0', packages=find_packages(),
    install_requires=['requests>=2.28', 'rich>=13.0', 'click>=8.0'],
    entry_points={'console_scripts': ['price-alert=alerts.cli:main']}, author='Kabutoxyz',
    description='Cryptocurrency price alert system', python_requires='>=3.9')
