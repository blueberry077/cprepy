# ⚙️ cprepy
![Lang](https://img.shields.io/badge/language-Python-blue?style=flat-square&logo=c) ![License](https://img.shields.io/badge/license-MIT-green?style=flat-square) ![Status](https://img.shields.io/badge/status-WIP-orange?style=flat-square)

cprepy is a small C/C++ preprocessor written in Python.  
It allows custom directives, currently supporting:

- `#include` from HTTP / HTTPS URLs
- `#ifdef/ifndef` to check if a file exists
- (future custom commands can be added easily)

It reads a source file, resolves the directives, and outputs a new source file ready for compilation.

## Requirements

cprepy requires Python 3 and the `requests` module.  
Install dependencies with:
```bash
pip install -r requirements.txt
```

## Usage

```bash
python cprepy.py <filename> <outputfile>
```