#!/usr/bin/env bash
# Run the FastAPI example app and show sample curl commands.
echo "Install dependencies: pip install -r requirements.txt"
echo "Run server: uvicorn main:app --reload --port 8000"
echo ""
echo "Sample curl commands:"
echo "curl http://127.0.0.1:8000/"
echo 'curl -X POST http://127.0.0.1:8000/users -H "Content-Type: application/json" -d '{"username":"kim","email":"kim@example.com"}''
echo 'curl -X POST http://127.0.0.1:8000/items -H "Content-Type: application/json" -d '{"name":"apple","price":1.23}''
echo 'curl -F "file=@/path/to/local/file.txt" http://127.0.0.1:8000/uploadfile'
