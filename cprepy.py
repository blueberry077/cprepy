# ------------------------------------------------
# cprepy
#
# File: cprepy.py
# Created: 2025-09-22
# Author: Marc-Daniel DALEBA
# Description:
#   cprepy is C/C++ Preprocessor written in Python
#   It currently allows to include files from:
#     . HTTP and HTTPS URLs
#   
#   It generates a new source file and resolves
#   includes.
#
#
#
#
# ------------------------------------------------
import os
import sys
import requests

def preprocess(file: str, output_file: str) -> None:
  line_count = 0
  with open(file, "r") as f:
    lines = f.readlines()
  
  output = []
  for line in lines:
    line_count += 1
    if line.startswith("#include"): # include preprocessor
      path_idx = line.find('<')
      path_idx2 = line.find('>')
      path = line[path_idx + 1:path_idx2]
      if path.startswith("http://") or path.startswith("https://"):
        r = requests.get(path)
        if not r.ok:
          print(f"line {line_count}: failed to download {path} : status {r.status_code}")
          continue
        include_filename = path[path.rfind('/')+1:]
        with open("cprepy/" + include_filename, "w") as inclf:
          inclf.write(r.text)
          
        output.append(f"#include <cprepy/{include_filename}>\n")
        continue
        
    output.append(line)
  
  with open(output_file, "w") as f:
    f.writelines(output)

def main() -> None:
  if len(sys.argv) < 3:
    print("cprepy - Marc-Daniel DALEBA - v1.0")
    print("preprocessor for C in Python\n")
    print("error: no file to preprocess provided")
    print("usage: python cprepy.py <filename> <outputfile>")
    return
    
  os.makedirs("cprepy", exist_ok=True)
  preprocess(sys.argv[1], sys.argv[2])

if __name__ == "__main__":
  main()