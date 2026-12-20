# Gemini App connection guide

## What the skill can and cannot do
A Gemini Skill is a reusable instruction package. It does not execute local scripts or make arbitrary network requests. The Auto Mesin renderer is a separate MCP server.

Google's custom Connected Apps feature can connect an MCP server to Gemini Apps, but eligibility and rollout are restricted. Google's current help page says custom apps require a personal Google Account, Keep Activity enabled, age 18+, and currently US availability. Check the current Google help page before planning direct connection from another country:
https://support.google.com/gemini/answer/17209137

## Components
- `gemini-skill/SKILL.md`: upload this folder as a Gemini Skill.
- `engine/server.py`: MCP server with engine_status and render_video tools.
- `engine/Dockerfile`: container image for a Linux host with FFmpeg.
- `engine/requirements.txt`: Python dependencies.

## Run locally for testing
Requires Python 3.11+, FFmpeg, and fonts:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r engine/requirements.txt
python engine/server.py
```
The MCP endpoint is served at the Streamable HTTP endpoint exposed by FastMCP (normally `http://127.0.0.1:8000/mcp`). Keep it bound to localhost for local testing.

## Deploying to a cloud server
Build the container:
```bash
docker build -f engine/Dockerfile -t auto-mesin-renderer .
docker run -d --name auto-mesin-renderer -p 127.0.0.1:8000:8000 -v auto-mesin-data:/data auto-mesin-renderer
```
Do not expose this starter server directly to the public internet. Put it behind HTTPS and a properly configured authentication gateway / private access layer before allowing remote clients. Use a strong unique credential, rate limits, disk quotas, and job limits. Never put server secrets in a Gemini Skill file.

## First renderer limitations
The initial render tool creates MP4 kinetic-typography scenes using Pillow + FFmpeg. It does not yet synthesize animated stickman, cartoon, realistic or 3D footage. Blender is detected separately and will be integrated as a later renderer module. The current MCP tool renders synchronously and returns the output path on the server; a secure download endpoint and asynchronous job queue are future steps.

## Gemini skill installation
In Gemini web app, open Customize > Skills > Create > Upload skill, then upload the `gemini-skill` folder (or create manually and paste SKILL.md). Gemini's official guide documents folder upload with SKILL.md:
https://support.google.com/gemini/answer/17094296
