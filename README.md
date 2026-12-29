START

Create GRAPH using adjacency list

FUNCTION BFS(start):

    Create empty VISITED set
    Create QUEUE and insert START node

    WHILE QUEUE is not empty:

        Remove first node from QUEUE

        IF node is not in VISITED:

            PRINT node
            Add node to VISITED

            FOR each NEIGHBOR of node:

                IF neighbor is not in VISITED:
                    Insert neighbor into QUEUE

FUNCTION DFS(node, VISITED):

    IF node is not in VISITED:

        PRINT node
        Add node to VISITED

        FOR each NEIGHBOR of node:
            CALL DFS(neighbor, VISITED)


PRINT "BFS Traversal"
CALL BFS(start node)

PRINT "DFS Traversal"
Create empty VISITED set
CALL DFS(start node, VISITED)

STOP
