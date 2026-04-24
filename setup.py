from setuptools import setup

package_name = 'params_demo'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    entry_points={
        'console_scripts': [
            'params_node = params_demo.params_node:main',
        ],
    },
)
