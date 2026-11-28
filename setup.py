from glob import glob

from setuptools import setup

package_name = 'tf2_python_capabilities_demo'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Fraunhofer IPA',
    maintainer_email='ipa@fhg.de',
    description='Short Python examples of tf2',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'static_broadcaster = tf2_python_capabilities_demo.static_broadcaster:main',
            'dynamic_broadcaster = tf2_python_capabilities_demo.dynamic_broadcaster:main',
            'listener = tf2_python_capabilities_demo.listener:main',
            'transform_point = tf2_python_capabilities_demo.transform_point:main',
        ],
    },
)
