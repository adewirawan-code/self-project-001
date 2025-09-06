#!/bin/bash
# test_mongodb.sh

echo "Testing MongoDB connection..."

# Test if container is running
if docker ps | grep -q mongodb; then
    echo "✓ MongoDB container is running"
    
    # Test connection
    result=$(docker exec -it mongodb mongo --eval "db.adminCommand('ping')" --quiet)
    if echo "$result" | grep -q '"ok" : 1'; then
        echo "✓ MongoDB connection successful"
        echo "Response: $result"
    else
        echo "✗ MongoDB connection failed"
        echo "Response: $result"
    fi
else
    echo "✗ MongoDB container is not running"
    echo "Starting container..."
    docker start mongodb
    sleep 3
    docker exec -it mongodb mongo --eval "db.adminCommand('ping')"
fi
