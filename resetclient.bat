@echo off
rem rm -Recurse -Force chroma_db
rmdir /s /q chroma_db
python src/embedder.py
python src/query.py