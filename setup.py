import os

from setuptools import setup

about = {}
here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, 'google_serp_api', '__version__.py'), 'r', encoding='utf-8') as f:
    exec(f.read(), about)
with open(os.path.join(here, 'README.md'), 'r', encoding='utf-8') as f:
    readme = f.read()

setup(
    name='google-serp-api',
    version=about['__version__'],
    description='Google SERP API client for Python: get Google search results as JSON',
    long_description=readme,
    long_description_content_type='text/markdown',
    keywords='google serp, google serp api, google scraper, google search, serp, hasdata, web scraping',
    project_urls={
        'Homepage': 'https://hasdata.com/apis/google-serp-api?utm_source=github&utm_medium=syndication&utm_campaign=google-serp-api-python',
        'Documentation': 'https://docs.hasdata.com/apis/google-serp/serp?utm_source=github&utm_medium=syndication&utm_campaign=google-serp-api-python',
        'Source': 'https://github.com/HasData/google-serp-api-python',
    },
    author='HasData',
    author_email='info@hasdata.com',
    license='MIT',
    packages=['google_serp_api'],
    classifiers=[
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    python_requires='>=3.8',
    install_requires=['requests'],
)
