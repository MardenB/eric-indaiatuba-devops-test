# EX4: Advanced Linux Troubleshooting

## Objective
This exercise evaluates your deep understanding of Linux file descriptions, process management, and containerized debugging. 

## Scenario
You are provided with a `docker-compose.yml` that attempts to start a mission-critical telemetry service. However, the service crashes consistently with a "No space left on device" error.

To start the broken environment, run:
```bash
cd EX4
docker-compose up -d --build
```

If you check the container logs (`docker logs ex4-logger-1`), you will see the crash. 

## Requirements

1. **Diagnose the Root Cause**: Use advanced Linux command-line tools *inside* the container to figure out exactly why the operating system is throwing a disk full error despite the directory appearing empty. 
2. **Fix the Issue**: Modify the provided python scripts so that the container stays running successfully without causing a disk full error and the heartbeat writes continue indefinitely.
3. **Write a Post-Mortem**: In `EX4/post_mortem.md`, write a 1-2 paragraph description explaining *why* the crash happened technically and how your change fixed it. Ensure you mention the specific Linux command you used.

## Deliverables
1. The fixed script(s).
2. A completed `post_mortem.md` explaining the root cause.
