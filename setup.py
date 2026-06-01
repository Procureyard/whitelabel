# -*- coding: utf-8 -*-
from pathlib import Path
import re

from setuptools import find_packages, setup

requirements = Path("requirements.txt").read_text().splitlines()
install_requires = [req.strip() for req in requirements if req.strip()]

version_file = Path("whitelabel/__init__.py").read_text()
version_match = re.search(r"""^__version__\s*=\s*['"]([^'"]+)['"]""", version_file, re.M)
version = version_match.group(1) if version_match else "0.0.1"

setup(
	name='whitelabel',
	version=version,
	description='ERPNext Whitelabel',
	author='Bhavesh Maheshwari',
	author_email='maheshwaribhavesh95863@gmail.com',
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
