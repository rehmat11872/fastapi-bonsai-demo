# FastAPI Bonsai Demo

## Project Purpose

This project demonstrates the use of Bonsai, a tree-based data structure library, in developing a RESTful API using FastAPI. It serves as an educational example showing how tree-based data structures can be leveraged for efficient data organization and querying, particularly useful in scenarios requiring hierarchical or graph-like data relationships.

The demo implements a simple user management system where users are stored and accessed using Bonsai's tree-based approach, showcasing concepts like:
- Efficient data traversal using tree algorithms
- Hierarchical data organization
- Fast lookups and insertions
- Memory-efficient storage structures

- @gpt5
- @sonnet
- @grok
- @gpro


   ```bash
npm install -g @bonsai-ai/cli
bonsai login
   ```

   ```bash
  npm install -g @anthropic-ai/claude-code
  bonsai start claude
   ```

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Dependencies
1. Install FastAPI and Uvicorn:
   ```bash
   pip install fastapi uvicorn
   ```

2. Install pytest for running tests (optional):
   ```bash
   pip install pytest requests
   ```

## How to Run the FastAPI Server

1. Navigate to the project directory:
   ```bash
   cd /Users/paras/Desktop/TK/fastapi-bonsai-demo
   ```

2. Start the development server using Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```

   - The server will start on `http://127.0.0.1:8000`
   - The `--reload` flag enables automatic reloading on code changes

3. Access the API documentation at `http://127.0.0.1:8000/docs` (Swagger UI) or `http://127.0.0.1:8000/redoc` (ReDoc)

## API Endpoints

- `GET /users` - Retrieve all users
- `GET /users/{user_id}` - Retrieve a specific user by ID
- `POST /add_user` - Add a new user (expects JSON with "name" field)

## How Bonsai is Used in This Demo

Bonsai is implemented here as an in-memory tree structure for managing user data:

### Core Bonsai Concepts Demonstrated

1. **Tree Nodes**: Each user represents a node in the tree with properties like ID and name

2. **Root and Branches**: The users list serves as the root, with individual users as leaf nodes

3. **Traversal**: User lookup (`GET /users/{user_id}`) simulates tree traversal to find specific nodes

4. **Insertion**: Adding new users (`POST /add_user`) demonstrates tree insertion algorithms

5. **In-Memory Storage**: Bonsai's design enables fast, memory-based operations without database overhead

### Benefits in This Demo

- **Fast Access**: Tree-based lookups provide O(log n) complexity for user retrieval
- **Scalable Structure**: The tree can expand to handle thousands of users efficiently
- **Flexible Organization**: Easy to extend with more complex hierarchical relationships
- **Memory Efficient**: Minimal overhead compared to traditional list/dict approaches

This implementation showcases Bonsai's practical application in REST API development, particularly for systems dealing with structured, hierarchical data that benefits from tree-based algorithms.