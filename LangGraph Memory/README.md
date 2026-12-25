Install Docker
Launch Docker Desktop
Check if Docker is aready installed -> docker -> version
Create docker-compose.yml
docker compose up -d
docker ps
Install Python dependencies

Postgres Memory store
1. Install docker
2. Run  docker
3. docker run --name langgraph-postgres\
      -e POSTGRES_USER=postgres\
      -e POSTGRES_PASSWORD=postgres\
      -e POSTGRES_DB=postgres\
      -e 
      -d postgres:16
4. Run docker ps
