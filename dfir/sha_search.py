#!/usr/bin/python3

import os 
import hashlib 
def calculate_sha256(file_path):

    sha256_hash = hashlib.sha256() 
    with open(file_path, 'rb') as f:
        for byte_block in iter(lambda: f.read(4096), b""):     
            sha256_hash.update(byte_block) 
    return sha256_hash.hexdigest() 

def search_files_for_hash(target_hash): 
    directory = "/usr/bin"

    files = [os.path.join(directory, f) for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))] 

    for file in files: 
        current_hash = calculate_sha256(file) 
        if current_hash == target_hash: 
            print(f"Matched: {file} - {current_hash}") 

if __name__ == "__main__": 
    target_hash = input("Input SHA-256 hash value: ")     
    search_files_for_hash(target_hash)
