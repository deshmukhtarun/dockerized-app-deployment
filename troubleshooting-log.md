# Docker Troubleshooting Log

## Issue 1 - Container Crash Recovery
**Date:** 18/03/2026
**Problem:** Container stopped unexpectedly
**Commands Used:**
- docker stop flask-container (simulated)
- curl http://localhost:5000 (confirmed: connection refused)
- docker ps (confirmed: no running containers)
- docker ps -a (confirmed: Exited 137)
- docker start flask-container (resolved)
**Root Cause:** Container stopped — not running
**Resolution:** docker start restores container state
**Learning:** docker ps -a shows all containers including stopped ones

## Issue 2 - Wrong Port Mapping
**Date:** 18/03/2026
**Problem:** Application not accessible on expected port
**Commands Used:**
- docker run -d -p 9090:5000 (simulated wrong mapping)
- curl http://localhost:5000 (still worked - original container)
- curl http://localhost:9090 (worked on wrong port)
- docker ps (showed both containers with different ports)
**Root Cause:** Port mapping set to 9090 instead of 5000
**Resolution:** Stop container, redeploy with correct port
**Learning:** Always verify port mapping with docker ps after deployment

## Issue 3 - Environment Configuration
**Date:** 18/03/2026
**Demonstrated:** Runtime environment variable injection
**Commands Used:**
- docker run -e APP_ENV=staging (staging environment)
- curl http://localhost:5001 | grep Environment (confirmed staging)
**Learning:** -e flag injects env vars without rebuilding image
